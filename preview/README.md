# WillOban Sans 1.002 · experimental Latin extension

This folder contains a test build. The parent repository and the live website still distribute RC2. Use only one build at a time because the font family names match.

[Download the test ZIP](WillObanSans-Fonts.zip) · [SHA-256](SHA256SUMS) · [Per-font results](verified.json)

The patch adds 29 code points for letters, spacing modifiers and combining marks. All 18 static styles retain the outlines and horizontal metrics of the 1,018 previously encoded characters. All 24 output files passed OpenType Sanitizer. Each has 1,047 encoded characters.

## Google Fonts profile

FontBakery 1.1.0 with network checks enabled on the two catalog candidates.

| Build | Pass | Fail | Warnings | Info | Skipped |
|---|---:|---:|---:|---:|---:|
| RC2 | 263 | 2 | 16 | 17 | 157 |
| Test 1.002 | 262 | 0 | 19 | 17 | 157 |

Both language shaping failures became warnings. Shaperglot 1.2.2 found zero mandatory failures across 648 language profiles per candidate. Auxiliary coverage and mark placement still need review. The italic file now exceeds the recommended size. Other warnings include soft-dotted letters, carons, overlapping segments, the linear weight axis, soft hyphen, catalog article, subsets and vendor ID. These tests do not establish native readability or Google approval.

## Reproduce

Use a fresh checkout of this branch with Python 3.12 and Bash. Run from the root. This replaces generated files in that checkout.

~~~sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt 'fontbakery[googlefonts]==1.1.0' 'shaperglot==1.2.2'
git apply preview/extended.patch
bash sources/build.sh
python preview/check_extended.py
fontbakery check-googlefonts --json qa/extended.json submission/*.ttf
~~~

The checksum in this folder identifies the supplied ZIP. Archive timestamps may differ when rebuilding. Compare individual font hashes in verified.json.
