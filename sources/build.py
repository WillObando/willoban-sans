"""Execute from any directory with Python 3.12."""
import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for path in ('fonts/variable','fonts/ttf','fonts/web','qa'):
 (root/path).mkdir(exist_ok=True,parents=True)
for task in ['engine.py','static.py','verify.py','coverage.py']:
 subprocess.run([sys.executable,str(root/'sources'/task)],cwd=root,check=True)
