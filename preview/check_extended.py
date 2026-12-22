"""Run after bash sources/build.sh with fontbakery[googlefonts] 1.1.0 installed."""
from pathlib import Path
from shaperglot import Checker, Languages
from glyphsets import languages_per_glyphset, get_glyphsets_fulfilled
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
files = sorted((root / "submission").glob("*.ttf"))
if len(files) != 2:
    raise SystemExit("Expected both catalog candidates")
languages = Languages()
failed = False
for path in files:
    font = TTFont(path)
    checker = Checker(str(path))
    sets = get_glyphsets_fulfilled(font)
    codes = sorted({code for name, values in sets.items()
                    if values["percentage"] > 0.8
                    for code in languages_per_glyphset(name)})
    if not codes:
        raise SystemExit("No eligible language profiles")
    failures = [(code, item.message) for code in codes
                for item in checker.check(languages[code]).fails]
    print(path.name, len(codes), "language profiles,", len(failures), "failures")
    for code, message in failures:
        print(code, message)
    failed |= bool(failures)
raise SystemExit(int(failed))
