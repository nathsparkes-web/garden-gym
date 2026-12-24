#!/usr/bin/env python3
"""Bake every view of scene.html to WebP and write a self-contained index.html.
Usage: python3 build.py   (needs Google Chrome; takes about a minute)"""
import subprocess, re, json, html, os, tempfile, sys
HERE=os.path.dirname(os.path.abspath(__file__))
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
Q=sys.argv[1] if len(sys.argv)>1 else '0.8'
with tempfile.TemporaryDirectory() as ud:
    dom=subprocess.run([CH,'--headless=new',f'--user-data-dir={ud}','--use-angle=metal','--ignore-gpu-blocklist',
        '--window-size=2560,1440','--hide-scrollbars','--virtual-time-budget=300000','--dump-dom',
        f'file://{HERE}/scene.html#bake=1&q={Q}'],capture_output=True,text=True,timeout=600).stdout
m=re.search(r'<pre id="out">(.*?)</pre>',dom,re.S)
if not m: sys.exit('bake failed: no output from scene.html')
imgs=json.loads(html.unescape(m.group(1)))
page=open(os.path.join(HERE,'page.html')).read().replace('/*IMAGES*/',json.dumps(imgs))
open(os.path.join(HERE,'index.html'),'w').write(page)
print(f'{len(imgs)} images · index.html {os.path.getsize(os.path.join(HERE,"index.html"))/1e6:.1f} MB')
