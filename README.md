# Motif Code and Motif Mono

Two typefaces from [Microtone](https://microtone.cc), the microtonal tracker: **Motif Code** for editors, and **Motif Mono**, the same letters all on one cell, for terminals. Each has its own archive in every release.

- [Motif Code](#motif-code)
- [Motif Mono](#motif-mono)
- [Installing](#installing)

## Motif Code

![Motif Code in an editor: a program in the Motif language, highlighted in the Syntello colour scheme](specimen/usage-tml.png)

Motif Code is the typeface of the code editor in [Microtone](https://microtone.cc), the microtonal tracker, where songs can be written as programs in its Motif language. It is made from [Chivo Mono](https://github.com/Omnibus-Type/Chivo) for text that is read as much as it is typed, and it works just as well for any other language.

- **Restricted proportional.** `i I l` take three quarters of a cell and `M m W w` one and a quarter; every other character — digits, punctuation, brackets, operators, the space — stays on the cell. A narrow letter no longer floats in a wide slot and an `m` no longer squeezes three stems into one, while indentation, numbers and brackets still line up. The narrowed and widened letters keep the stems their neighbours have (`n`, `H`) at every weight.
- **O and 0 told apart without a slash or a dot**: the capital O is square and wide, the zero narrow and oval, the way HP's terminals did it.
- **Open C, G and c**, so they do not close up towards O, 0 and 6, or e and o, at small sizes and heavy weights.
- **Music in the font**: ♯ ♮ ♭ 𝄪 𝄫, the triple flat and the Stein-Zimmermann quarter-tone accidentals (Unicode 18), drawn with the letters' own strokes so that they follow the weight, and the twelve Chinese pitch names 黃 大 太 夾 姑 仲 蕤 林 夷 南 無 應, two cells wide.
- **Variable from Thin to Black**, roman and italic, and a static font for each of the nine named weights.

![The nine weights, roman and italic](specimen/styles.png)

### Not strictly monospaced

Motif Code trades exact columns in words for even words. Text lined up with spaces *after* letters — trailing comments, tables in comments — drifts by a quarter of a cell for every narrow or wide letter before it, as the trailing comments in the picture above do; anything that starts at the same indentation, and every column of digits, still lines up. The font does not claim to be fixed-pitch, so terminal emulators and editors that offer only monospaced fonts will not list it (in JetBrains IDEs, untick *Show only monospaced fonts*). For those there is Motif Mono.

| Width | Characters |
|---|---|
| ¾ cell (450 units) | `i I l` and their accented forms, `ı`, `ł` |
| 1¼ cell (750 units) | `M m W w` and their accented forms |
| 2 cells (1200 units) | the twelve pitch names |
| 1 cell (600 units) | everything else |

### More of it at work

![Motif Code showing Python](specimen/usage-python.png)

![Motif Code showing JavaScript](specimen/usage-javascript.png)

The pictures are drawn by the build from the fonts it has just made, in [Syntello colour scheme](https://github.com/curioustorvald/syntello-color-scheme), the light IntelliJ colour scheme Microtone's code editor follows; the Python is part of this font's own build, the JavaScript and the Motif program are Microtone's.

### Character set

664 characters: Basic Latin, Latin-1, Latin Extended-A and -B and Latin Extended Additional (Vietnamese included), the combining marks they use, general punctuation, super- and subscripts, currency signs, a few letterlike and mathematical symbols, and the music above. There are no box-drawing characters, arrows, Greek or Cyrillic letters, Powerline symbols or programming ligatures; a system with a fallback font draws those from it.

## Motif Mono

![Motif Mono in a terminal: a Powerline prompt, a file tree, code page 437, a graph in braille, bars, and boxes in every style](specimen/terminal.png)

Motif Mono is Motif Code with every letter on the cell — its O and 0, its open C, G and e, its round D — and with everything a terminal draws that is not text. Its characters are 600 units wide, all of them, at every weight and in the italic, and it says so, so terminals list it. There are 1,668 of them.

- **Box drawing that closes**: all 128 characters, light, heavy, double, dashed and rounded, their junctions one clean outline each. The lines grow heavier with the weight but stay where they are, and stand upright in the italic, so a bold or italic corner meets a regular side.
- **Blocks and shades**: halves, eighths, quadrants, and the shades as the VGA's font has them, dot for dot.
- **Legacy computing**: the sextants, diagonals, eighths and fills of U+1FB00–1FBAF, for pictures made of characters.
- **Braille**, all 256 patterns, the dots evenly spaced from cell to cell, so that graphs have no seams.
- **Powerline**: the branch, the line and column marks, the padlock, and the solid and outlined separators, pointed, round and slanted (U+E0A0–E0A3, U+E0B0–E0BF).
- **What programs print**: arrows, the geometric shapes, ticks, crosses and ballot boxes, `❯` and `➜`, the stars and asterisks of spinners, `⚠` and `ℹ`, the keyboard's `⇧ ⌃ ⌥ ⌘ ⏎ ⌫ ⎋`, bracket pieces, the pictures of the control codes, mathematical operators.
- **Code pages 437, 850, 858 and 1252, and the VT100's line-drawing set, complete.**

![The nine weights of Motif Mono, roman and italic](specimen/styles-mono.png)

### What to know

- Many terminals (Windows Terminal, kitty, Ghostty, WezTerm, foot, GNOME Terminal and Konsole among them) can draw boxes and blocks themselves instead of taking them from the font. In Konsole it is a setting of the profile.
- The line is 1190 units high, 1.19 times the size, in every program: the metrics that Windows, macOS and Linux each read all say the same. In older Windows programs the topmost marks of stacked accents (Ấ) can be cut off for it.
- The twelve pitch names are left out. They are two cells wide, and one such character is enough for some terminals to take the whole font for a proportional one; a fallback font draws them.
- Of Greek there is what code page 437 has, and `Δ`, `θ` and `λ`: `Γ Δ Θ Σ Φ Ω α δ ε θ λ μ π σ τ φ`. It is for formulas and prompts, not for text in Greek. There is no Cyrillic.
- Emoji, and the symbols that a terminal gives two cells to (⚡ ✅ ❌), are left to an emoji font. So are the Nerd Fonts' icons.
- There are no programming ligatures.

## Installing

- **Desktop**: install the static fonts in `fonts/ttf/`, or the two variable fonts in `fonts/variable/` — one set or the other, not both, since they share their names. For a terminal take the static ones: more of them find the bold and the italic that way.
- **Terminals**: choose *Motif Mono*, for instance `font_family Motif Mono` in kitty, `family = "Motif Mono"` under `[font.normal]` in Alacritty, `font-family = Motif Mono` in Ghostty, `"font": { "face": "Motif Mono" }` in Windows Terminal, `xterm -fa "Motif Mono" -fs 12`.
- **Editors**: choose *Motif Code*. In VS Code, `"editor.fontFamily": "'Motif Code'"` and `"terminal.integrated.fontFamily": "'Motif Mono'"`; any weight from 100 to 900 is there (`"editor.fontWeight"`).
- **The web**: serve the files in `fonts/webfonts/`; Motif Mono's two are declared the same way.

```css
@font-face {
  font-family: "Motif Code";
  src: url("MotifCode-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}
@font-face {
  font-family: "Motif Code";
  src: url("MotifCode-Italic-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: italic;
  font-display: swap;
}
code, pre { font-family: "Motif Code", ui-monospace, monospace; }
```

The variable fonts' default instance is Medium (500), the weight Chivo Mono itself is drawn at; set a weight to get another. The fonts are unhinted and ask for smooth rendering at every size.

## Building

```sh
python3 build_dist_package.py              # fonts, specimen pictures, and both archives in dist/
python3 build_dist_package.py --no-images  # without the pictures
```

Needs Python 3.11+ and fontTools with brotli; the pictures need Pillow and Pygments. The build stops if Motif Mono lacks a character it promises above, has one off the cell, or has a line that stops short of the cell's edge. It is deterministic: the same sources and `motif.toml` make the same bytes, the archive included, and `fonts/` is committed so that the fonts can be taken straight from the repository.

Everything is fontTools working on Chivo Mono's own variable fonts (`sources/`), in `motiffont/`: each letter that changes width takes its horizontal coordinates from the weight whose stems, scaled, come out as thick as its neighbours', so it is neither bolder nor lighter for being wider or narrower; the O is redrawn as a superellipse in each master; the terminals of C, G and c are cut further round the bowl and the curves into them refitted with the points they had; and the musical symbols are centre lines stroked with an elliptical nib whose axes are Chivo's stem and bar at that weight. What a terminal draws is in `motiffont/cells.py`, for whatever meets the edge of the cell, and `motiffont/signs.py`, for the rest. The box-drawing characters, blocks and mosaics are drawn from their Unicode names ("BOX DRAWINGS DOWN LIGHT AND RIGHT HEAVY"), which say what each looks like. Every dial is in `motif.toml`, with a comment. (The file also configures Microtone's other Motif faces, which this repository does not build. Microtone itself uses Motif Mono without the terminal's characters.)

Motif is made in Microtone, and this repository carries a copy of what these two faces are built from. `python3 build_dist_package.py --sync [PATH]` refreshes `motiffont/`, the files in `sources/`, `motif.toml`, `OFL.txt` and the colour scheme from a Microtone checkout (by default `../microtone-js`) before building.

## Licence

The fonts are licensed under the [SIL Open Font License 1.1](OFL.txt), as their sources are:

- Chivo Mono, © 2018 The Chivo Project Authors (Omnibus-Type). *Chivo is a trademark of Omnibus-Type*, which is why this is called Motif.
- Chiron Hei HK, © 2023–2026 Tamcy, based on Source Han Sans, © 2014–2025 Adobe, for the twelve pitch names (`sources/ChironHeiHK-LICENSE.md`).
- The Motif modifications and symbols, © 2026 The Microtone Project Authors.

Neither source declares a Reserved Font Name.

The build scripts (`build_dist_package.py`, `specimen.py`, `motiffont/`) are part of Microtone and licensed under the [GNU General Public License, version 3 or later](COPYING); so are the code samples in `specimen/samples/`, which are excerpts of it.

## Versions

- **1.007** (2026-12-31) — **Motif Mono** released beside Motif Code: strictly monospaced, with an italic, and with the box drawing, blocks, braille, Powerline marks, arrows and symbols that terminals draw. Motif Code is unchanged.
- **1.006** (2026-10-28) — `D` given a round bowl, half an ellipse from bar to bar, so it stands apart from the square `O` and the narrow, oval `0`; `Ð` and `Đ` follow it.
- **1.005** (2026-10-24) — `e`, `5`, `6` and `9` opened like `C`, `G` and `c`, their ends stopping further round the curve, so `6` and `9` stands apart from `8` (nice!), `5` from `S` and `e` from `o`; `G` a little more open; `z` drawn wider in its own cell, as wide as `n` and `x` (Chivo Mono's is narrower), its strokes no heavier.
- **1.004** (2026-10-23) — `f`, `j` and `t` joins the Team Narrow — they now share the width with `i`, `l` and `I`.
- **1.003** (2026-10-22) — longer dashes: the hyphen 400 units (Chivo's 253), so `-=` and `--` no longer read as `.=` and `..`; the en dash 512 (400); the em dash 640 (600) on a 750-unit cell, like `M` and `W`.
- **1.002** (2026-10-21) — the first release: Motif Code as Microtone ships it, roman and italic, variable and static.
