from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import base64,os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
with ZipFile('WillObanSans-Fonts.zip','w',ZIP_DEFLATED) as z:
 for f in sorted(Path('fonts').glob('*/*')):
  if f.is_file() and f.name!='OFL.txt':z.write(f)
 for f in ['OFL.txt','INSTALL.md','AUTHORS.txt']:z.write(f)
# Standalone local tester. The download embeds all installable styles and the OFL.
css=Path('fonts/web/WillObanSans.css').read_text()
def data(path,mime):return 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()
for p in Path('fonts/web').glob('*.woff2'):css=css.replace(p.name,data(p,'font/woff2'))
html=Path('index.html').read_text().replace('<link rel="stylesheet" href="fonts/web/WillObanSans.css">','<style>'+css+'</style>')
html=html.replace('href="WillObanSans-Fonts.zip" download','href="'+data(Path('WillObanSans-Fonts.zip'),'application/zip')+'" download="WillObanSans-Fonts.zip"')
Path('WillObanSans.html').write_text(html)
