#!/usr/bin/env python3
"""Build the Motif Code and Motif Mono release from the sources in this
repository.

    python3 build_dist_package.py               fonts, specimen images, archives
    python3 build_dist_package.py --no-images   …without the specimen images
    python3 build_dist_package.py --sync [PATH] first take motiffont/, sources/,
                                                motif.toml, OFL.txt and the colour
                                                scheme from a Microtone checkout
                                                (default ../microtone-js)

Writes
    fonts/variable/   MotifCode[wght].ttf, MotifCode-Italic[wght].ttf, and
                      MotifMono the same
    fonts/ttf/        a static font for every named weight, roman and italic
    fonts/webfonts/   MotifCode-Variable.woff2, MotifCode-Italic-Variable.woff2, …
    specimen/*.png    the faces at work, and every weight
    dist/MotifCode-<version>.zip and MotifMono-<version>.zip, what a release attaches

Needs Python 3.11+ and fontTools with brotli; the images need Pillow and
Pygments. Deterministic: the same sources and motif.toml make the same bytes,
the archive included (every date in it is motif.toml's).
"""

import argparse
import os
import shutil
import sys
import tomllib
import zipfile
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from motiffont import assemble, cells, faces  # noqa: E402
from motiffont.assemble import WEIGHTS  # noqa: E402

CODE, MONO = "Motif Code", "Motif Mono"
FAMILIES = {CODE: {}, MONO: dict(mono=True, terminal=True)}  # and how faces.build_code makes each
FONTS, SPECIMEN, DIST = HERE / "fonts", HERE / "specimen", HERE / "dist"

# Microtone is where Motif is made; this repository carries a copy of what
# these two faces are built from (its other typefaces have sources there too).
SYNC = {
    "design-system/fonts/motiffont": "motiffont",
    **{f"design-system/fonts/sources/{name}": f"sources/{name}" for name in
       (faces.ROMAN, faces.ITALIC, faces.CHIRON_SUBSET, "ChironHeiHK-LICENSE.md")},
    "design-system/fonts/motif.toml": "motif.toml",
    "design-system/fonts/OFL.txt": "OFL.txt",
    "Syntello.v1.icls": "specimen/Syntello.v1.icls",
}

SAMPLES = [
    dict(out="usage-tml.png", file="specimen/samples/huygens_clock.tml", lang="tml", title="Huygens_clock.tml",
         start="// Major triads climbing", end="// A voicing for each", caret=("LADDER", 1)),
    dict(out="usage-python.png", file="motiffont/widths.py", lang="python", title="widths.py",
         start="def matched_weights", end="def fitted_rescale", caret=("target", 1)),
    dict(out="usage-javascript.png", file="specimen/samples/scroll.js", lang="javascript", title="scroll.js",
         start="/**", end=None, caret=("total", 1)),
]
STYLES_TEXT = "fn tile(Mw, il) => [0O, 1lI] ♯♭ 黃"
MONO_STYLES_TEXT = "Mwil 0O 1lI ╠═╦╗┝━┯╮ ░▒▓█ ⣠⣾⡇ → ✔ ❯"


def load_config():
    with open(HERE / "motif.toml", "rb") as f:
        return tomllib.load(f)


def sync(checkout):
    for src, dst in SYNC.items():
        a, b = checkout / src, HERE / dst
        if not a.exists():
            sys.exit(f"{a} is missing: is {checkout} a Microtone checkout?")
        if a.is_dir():
            shutil.rmtree(b, ignore_errors=True)
            shutil.copytree(a, b, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(a, b)
        print(f"  synced {dst}")


def style_of(weight, italic):
    """The style name: "Thin", "Regular", "Italic", "Bold Italic"…"""
    label = dict(WEIGHTS)[weight]
    if not italic:
        return label
    return "Italic" if label == "Regular" else f"{label} Italic"


def ps_name(family):
    return family.replace(" ", "")


def static_path(family, weight, italic):
    return FONTS / "ttf" / f"{ps_name(family)}-{style_of(weight, italic).replace(' ', '')}.ttf"


def name_static(font, whole, weight, italic, version):
    """Name a static instance the way installers group them: Regular, Italic,
    Bold and Bold Italic as one family, every other weight as a family of its
    own (Regular and Italic), and the whole set under one typographic family."""
    style = style_of(weight, italic)
    ribbi = weight in (400, 700)
    family = whole if ribbi else f"{whole} {dict(WEIGHTS)[weight]}"
    sub = ("Bold " if weight == 700 else "") + ("Italic" if italic else "")
    sub = sub.strip() or "Regular"
    ps = f"{ps_name(whole)}-{style.replace(' ', '')}"
    name = font["name"]
    for nid in (1, 2, 3, 4, 6, 16, 17, 25):
        name.removeNames(nameID=nid)
    for nid, s in ((1, family), (2, sub), (3, f"{version};MCTN;{ps}"), (4, f"{whole} {style}"), (6, ps)):
        name.setName(s, nid, 3, 1, 0x409)
    if not ribbi:
        name.setName(whole, 16, 3, 1, 0x409)
        name.setName(style, 17, 3, 1, 0x409)
    os2 = font["OS/2"]
    os2.usWeightClass = weight
    sel = os2.fsSelection & ~(1 | 1 << 5 | 1 << 6)  # ITALIC, BOLD, REGULAR
    sel |= (1 if italic else 0) | (1 << 5 if weight == 700 else 0) | (1 << 6 if sub == "Regular" else 0)
    os2.fsSelection = sel
    font["head"].macStyle = (1 if weight == 700 else 0) | (2 if italic else 0)


def build_fonts(cfg):
    for d in ("variable", "ttf", "webfonts"):
        shutil.rmtree(FONTS / d, ignore_errors=True)
        (FONTS / d).mkdir(parents=True)
    for family, how in FAMILIES.items():
        for italic in (False, True):
            stem = ps_name(family) + ("-Italic" if italic else "")
            vf_path = FONTS / "variable" / f"{stem}[wght].ttf"
            assemble.save(faces.build_code(cfg, HERE / "sources", italic, **how), vf_path,
                          FONTS / "webfonts" / f"{stem}-Variable.woff2")  # no brackets in a URL
            vf = TTFont(vf_path, recalcTimestamp=False)
            for weight, _ in WEIGHTS:
                font = instancer.instantiateVariableFont(vf, {"wght": weight}, static=True)
                name_static(font, family, weight, italic, cfg["version"])
                font.save(static_path(family, weight, italic))
            print(f"  {family}{' Italic' if italic else ''}: {vf_path.relative_to(HERE)} "
                  f"and {len(WEIGHTS)} static weights")


# ── what a terminal needs of Motif Mono ─────────────────────────────────────

# The code pages of DOS and Windows, and what VT100 line drawing maps to.
CP437_PICTURES = "☺☻♥♦♣♠•◘○◙♂♀♪♫☼►◄↕‼¶§▬↨↑↓→←∟↔▲▼⌂"
DEC_GRAPHICS = "◆▒␉␌␍␊°±␤␋┘┐┌└┼⎺⎻─⎼⎽├┤┴┬│≤≥π≠£·"
CODE_PAGES = ("cp437", "cp850", "cp858", "cp1252")
RANGES = [(0x2500, 0x259F), (0x2800, 0x28FF), (0x1FB00, 0x1FB92), (0x1FB94, 0x1FBAF), (0xE0A0, 0xE0A3),
          (0xE0B0, 0xE0BF)]


def check_mono():
    """Stop the build if a Motif Mono file would disappoint a terminal: every
    glyph on the cell, one cell height in all three sets of metrics, the lines
    and blocks reaching past every edge they should meet, nothing missing."""
    needed = {ord(ch) for ch in CP437_PICTURES + DEC_GRAPHICS}
    needed |= {ord(ch) for page in CODE_PAGES for ch in bytes(range(0xA0 if page == "cp1252" else 0x80, 0x100)).decode(page)}
    needed |= {cp for a, b in RANGES for cp in range(a, b + 1)}
    files = [*sorted((FONTS / "variable").glob("MotifMono*")), *sorted((FONTS / "ttf").glob("MotifMono*"))]
    if len(files) != 2 + 2 * len(WEIGHTS):
        sys.exit(f"Motif Mono: {len(files)} files")
    for path in files:
        font = TTFont(path)
        cmap, glyf, hmtx = font.getBestCmap(), font["glyf"], font["hmtx"]
        hhea, os2 = font["hhea"], font["OS/2"]
        faults = []
        if missing := sorted(needed - cmap.keys()):
            faults.append("lacks " + " ".join(f"U+{cp:04X}" for cp in missing[:12]))
        if wide := [g for g in font.getGlyphOrder() if hmtx[g][0] not in (0, cells.W)]:
            faults.append(f"not on the cell: {wide[:8]}")
        if "HVAR" in font and any(v for item in font["HVAR"].table.VarStore.VarData for row in item.Item for v in row):
            faults.append("an advance changes with the weight")
        if not font["post"].isFixedPitch or os2.panose.bProportion != 9:
            faults.append("does not claim to be fixed-pitch")
        heights = {(hhea.ascent, -hhea.descent, hhea.lineGap), (os2.sTypoAscender, -os2.sTypoDescender, os2.sTypoLineGap),
                   (os2.usWinAscent, os2.usWinDescent, 0)}
        if len(heights) != 1:
            faults.append(f"more than one line height: {heights}")
        box = lambda ch: glyf[cmap[ord(ch)]]  # noqa: E731
        for ch in "─━═┼╋╬█":
            if not (box(ch).xMin < 0 and box(ch).xMax > cells.W):
                faults.append(f"{ch} stops short of the cell's sides")
        for ch in "│┃║┼╋╬█":
            if not (box(ch).yMin < hhea.descent and box(ch).yMax > hhea.ascent):
                faults.append(f"{ch} stops short of the line's height")
        if faults:
            sys.exit(f"{path.relative_to(HERE)}: " + "; ".join(faults))
    print(f"  {MONO}: {len(files)} files hold every character a terminal needs, on one cell")


def build_images():
    from PIL import ImageFont

    import specimen
    scheme = specimen.Scheme(SPECIMEN / "Syntello.v1.icls")
    def styles_of(family):
        out = {(bold, italic): ImageFont.truetype(str(static_path(family, 700 if bold else 400, italic)), specimen.SIZE)
               for bold in (False, True) for italic in (False, True)}
        out["label"] = ImageFont.truetype(str(static_path(CODE, 400, False)), specimen.LABEL)
        return out
    styles = styles_of(CODE)
    for s in SAMPLES:
        path = HERE / s["file"]
        code = path.read_text()
        runs = specimen.tml_runs(code) if s["lang"] == "tml" else specimen.pygments_runs(code, s["lang"])
        a, b = specimen.excerpt(path, s["start"], s["end"])
        specimen.render_editor(runs, a, b - a, scheme, styles, s["title"], s["caret"], SPECIMEN / s["out"])
        print(f"  specimen/{s['out']}")
    specimen.render_terminal(specimen.terminal_session(), scheme, styles_of(MONO), "motif@mono: ~", SPECIMEN / "terminal.png")
    print("  specimen/terminal.png")
    for family, text, out in ((CODE, STYLES_TEXT, "styles.png"), (MONO, MONO_STYLES_TEXT, "styles-mono.png")):
        specimen.render_styles([(w, label, static_path(family, w, False), static_path(family, w, True))
                                for w, label in WEIGHTS], scheme, text, SPECIMEN / out)
        print(f"  specimen/{out}")


def build_archives(cfg):
    """One archive for each family: its fonts, the licence and the README,
    dated with motif.toml's date so that it too is the same bytes every time."""
    DIST.mkdir(exist_ok=True)
    y, m, d = (int(p) for p in cfg["date"].split("-"))
    for family in FAMILIES:
        root = f"{ps_name(family)}-{cfg['version']}"
        out = DIST / f"{root}.zip"
        files = sorted(FONTS.rglob(f"{ps_name(family)}*")) + [HERE / "OFL.txt", HERE / "README.md"]
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for p in files:
                info = zipfile.ZipInfo(f"{root}/{p.relative_to(HERE).as_posix()}", date_time=(y, m, d, 0, 0, 0))
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes(), compresslevel=9)
        print(f"  {out.relative_to(HERE)}: {len(files)} files, {out.stat().st_size} bytes")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--sync", nargs="?", const=str(HERE.parent / "microtone-js"), metavar="PATH",
                    help="the Microtone checkout to refresh the sources from")
    args = ap.parse_args()
    if args.sync:
        sync(Path(args.sync).resolve())
        # motiffont was imported before the sync replaced it: build in a
        # fresh interpreter, or the fonts come from the old code.
        sys.stdout.flush()
        rest = ["--no-images"] if args.no_images else []
        os.execv(sys.executable, [sys.executable, __file__, *rest])
    cfg = load_config()
    build_fonts(cfg)
    check_mono()
    if not args.no_images:
        build_images()
    build_archives(cfg)


if __name__ == "__main__":
    main()
