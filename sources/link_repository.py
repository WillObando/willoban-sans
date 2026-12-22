"""Add a confirmed repository URL to submission documents without publishing anything."""
import sys,re,html
from pathlib import Path
url=sys.argv[1].rstrip('/')
if not re.fullmatch(r'https://github[.]com/[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+',url):
 raise SystemExit('Expected https://github.com/OWNER/REPOSITORY')
root=Path(__file__).resolve().parents[1]
target=root/'submission'/'DESCRIPTION.en_us.html'
text=target.read_text().split('<p>To contribute,')[0].rstrip()
target.write_text(text+'\n<p>To contribute, visit <a href="'+url+'">'+url.removeprefix('https://')+'</a>.</p>\n')
print(target)
