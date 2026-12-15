"""Renders the vector icons (docs/icons/*.svg, made by make_logo.py) to PNG with headless Chrome.
Run:  python scripts/render_icons.py"""
import os, pathlib, subprocess, tempfile
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
ICONS = ROOT / 'docs' / 'icons'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
TMP = pathlib.Path(tempfile.mkdtemp())

def render(svg, out, size, transparent=True):
    page = TMP / f'{out}.html'
    bg = 'transparent' if transparent else '#fff'
    page.write_text(f'<html><body style="margin:0;background:{bg}"><img src="{(ICONS / svg).as_uri()}" style="width:{size}px;height:{size}px;display:block"></body></html>')
    target = ICONS / out
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
                    f'--window-size={size},{size}', '--virtual-time-budget=2000', f'--screenshot={target}', page.as_uri()], check=True, capture_output=True)
    Image.open(target).convert('RGBA').save(target, optimize=True)
    print(out, size)

render('icon.svg', 'logo-full.png', 2048)          # high-resolution master
render('icon.svg', 'icon-1024.png', 1024)
render('icon.svg', 'icon-512.png', 512)
render('icon.svg', 'icon-192.png', 192)
render('icon-square.svg', 'icon-180.png', 180)       # iOS rounds the corners itself
render('icon.svg', 'favicon-32.png', 32)
render('icon-maskable.svg', 'icon-maskable-512.png', 512)
render('icon-square.svg', 'store-icon-512.png', 512)
