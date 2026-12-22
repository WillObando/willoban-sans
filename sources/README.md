# Will Oban Sans · editable RC2 sources

The catalog build uses **Will Oban Sans**. The original family uses **WillOban Sans**. The builds share PostScript identifiers, so install only one at a time.

| Designspace | Weight 100 | Weight 400 (default) | Weight 900 |
| --- | --- | --- | --- |
| [Roman](WillObanSans-Roman.designspace) | [Thin](WillObanSans-Thin.ufo) | [Regular](WillObanSans-Regular.ufo) | [Black](WillObanSans-Black.ufo) |
| [Italic](WillObanSans-Italic.designspace) | [Thin Italic](WillObanSans-ThinItalic.ufo) | [Italic](WillObanSans-Italic.ufo) | [Black Italic](WillObanSans-BlackItalic.ufo) |

Open either designspace in a UFO 3 editor. The six masters contain the original quadratic contours, Unicode mappings, horizontal advances and OpenType feature code from the RC2 Python generator. Keep point order and contour counts compatible across the three masters in each designspace. Edit mark positioning and kerning in each master's features.fea.

## Build from the UFO files

From the repository root, use Python 3.12 in a fresh environment.

~~~sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r sources/requirements-editable.txt
python sources/build_editable.py
~~~

The compiler reads the designspaces and UFOs directly. It writes two variable TTFs under `build/editable`. Each has nine named instances and a continuous 100–900 weight axis. The editable build is independent of the procedural release script. Running `sources/build.sh` regenerates release files from the Python generator and will not incorporate UFO changes.

## Check against RC2

~~~sh
python -m pip install opentype-sanitizer==9.2.0 uharfbuzz==0.57.0
python sources/check_editable.py
~~~

This baseline comparison checks the released catalog candidates in `submission`. Intentional design edits may change the results. The check compares geometry and advance widths at all three masters and sample shaping at six weights. It does not assert identical binary packaging. Both builds use the [SIL Open Font License 1.1](../OFL.txt).
