#!/usr/bin/env bash
# Install requirements.txt in a Python 3.12 environment before running.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export PYTHONUTF8=1
export PYTHONHASHSEED=0
export PYTHONOPTIMIZE=0
export SOURCE_DATE_EPOCH=1797811200
python sources/build.py
python sources/package.py
python - <<'PY'
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

archive = Path("WillObanSans-Fonts.zip")
with ZipFile(archive) as package:
    damaged = package.testzip()
    if damaged:
        raise SystemExit(f"Invalid ZIP entry: {damaged}")
    for entry in package.namelist():
        if package.read(entry) != Path(entry).read_bytes():
            raise SystemExit(f"Package mismatch: {entry}")
Path("SHA256SUMS").write_text(f"{sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n")
PY
