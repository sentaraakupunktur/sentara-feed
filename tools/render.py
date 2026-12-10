"""Render slide .dc.html (Design canvas) menjadi JPG 1080x1350 siap Instagram.

Pakai:
  python3 tools/render.py config.json
config.json:
  {"slides": ["/abs/Main.dc.html", ...],        # urutan slide
   "blobs": {"/_blob/<id>": "/abs/file.jpg"},    # gambar upload -> file lokal
   "out": "/abs/folder-output"}
Hasil: out/slide1.jpg ... slideN.jpg
"""
import json, os, re, shutil, sys, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image

cfg = json.load(open(sys.argv[1]))
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(cfg["out"], exist_ok=True)
work = tempfile.mkdtemp()
shutil.copytree(os.path.join(here, "fonts"), os.path.join(work, "fonts"))
fontcss = """@font-face{font-family:'Fredoka';src:url(fonts/Fredoka.ttf);font-weight:300 700}
@font-face{font-family:'Nunito';src:url(fonts/Nunito.ttf);font-weight:200 1000}
body{margin:0}"""
blobs = {}
for k, v in cfg.get("blobs", {}).items():
    name = os.path.basename(k) + os.path.splitext(v)[1]
    shutil.copy(v, os.path.join(work, name)); blobs[k] = name
chrome = next((p for p in ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"] if os.path.exists(p)), None)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, f in enumerate(cfg["slides"], 1):
        s = open(f).read()
        body = re.search(r"<x-dc>(.*)</x-dc>", s, re.S).group(1)
        body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
        for k, v in blobs.items():
            body = body.replace(k, v)
        html = f"<!doctype html><html><head><meta charset='utf-8'><style>{fontcss}</style></head><body>{body}</body></html>"
        hp = os.path.join(work, f"s{i}.html"); open(hp, "w").write(html)
        pg.goto("file://" + hp); pg.wait_for_timeout(800)
        png = os.path.join(work, f"s{i}.png")
        pg.screenshot(path=png, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        Image.open(png).convert("RGB").save(os.path.join(cfg["out"], f"slide{i}.jpg"), quality=92)
    b.close()
print("ok", len(cfg["slides"]))
