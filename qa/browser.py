from playwright.sync_api import sync_playwright
from pathlib import Path
from zipfile import ZipFile
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM'))
 t=b.new_page();errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
 for file in ['index.html','WillObanSans.html']:
  t.goto(Path(file).resolve().as_uri());print(t.evaluate('async()=>{await document.fonts.ready;return [...document.fonts].map(f=>f.status)}'))
  assert t.evaluate('Array.from(document.fonts).every(f=>f.status==="loaded")')
  for width in [360,390,768,1440]:
   t.set_viewport_size({'width':width,'height':860})
   for lang in ['en','es']:
    t.click('#language');assert t.evaluate('document.documentElement.lang')==lang
    assert t.evaluate('document.body.scrollWidth<=innerWidth'),(width,lang)
   t.locator('#sample').fill('¡Árbol! àÿ Ėß ƒ 123')
   t.locator('#w').fill('765');t.click('#it')
   assert t.eval_on_selector('#sample','s=>getComputedStyle(s).fontWeight==="765" && getComputedStyle(s).fontStyle==="italic"')
   t.click('#reset')
  with t.expect_download() as dl:t.locator('a').click()
  path=dl.value.path();assert Path(path).read_bytes()==Path('WillObanSans-Fonts.zip').read_bytes()
  print(file,'passed browser tests',b.version)
 assert not errors,errors
 b.close()
