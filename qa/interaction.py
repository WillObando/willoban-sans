from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--disable-gpu'])
 t=b.new_page(viewport={'width':360,'height':760})
 errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
 for file in ['lectura.html','index.html','WillObanSans.html']:
  t.goto(Path(file).resolve().as_uri());t.evaluate('document.fonts.ready')
  assert t.evaluate('Array.from(document.fonts).every(f=>f.status==="loaded")')
  blind=file=='lectura.html'
  sel='#lang' if blind else '#examples'
  for k in t.eval_on_selector_all(sel+' option','opts=>opts.map(o=>o.value).filter(Boolean)'):
   t.select_option(sel,k)
   assert t.evaluate('document.body.scrollWidth<=innerWidth'),(file,k)
   if blind:
    t.locator('footer button').first.click()
    assert 'WillOban' in t.inner_text('#answer')
   else:
    assert t.get_attribute('#sample','lang')==k
    t.check('#zero');assert t.eval_on_selector('#sample','x=>getComputedStyle(x).fontVariantNumeric==="slashed-zero"')
  print(file,'PASS')
 assert not errors,errors
 t.set_viewport_size({'width':1080,'height':1350});t.goto(Path('launch/specimen.html').resolve().as_uri());t.evaluate('document.fonts.ready')
 for i,el in enumerate(t.locator('section').all()):
  assert el.evaluate('e=>e.scrollWidth===1080 && e.scrollHeight===1350')
  el.screenshot(path=f'launch/WillOban-{i+1}.png')
 b.close()
