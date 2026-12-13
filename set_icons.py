"""Replace the default Capacitor launcher icons with the IT Strikers logo (adaptive + legacy)."""
import os
from PIL import Image, ImageDraw, ImageFilter

RES = 'android/app/src/main/res'
src = Image.open('tools/icon-1024.png').convert('RGB')
w, h = src.size
ring = []  # average colour of the image border, used as the adaptive-icon background
for i in range(0, w, 8):
    ring += [src.getpixel((i, 3)), src.getpixel((i, h - 4)), src.getpixel((3, i)), src.getpixel((w - 4, i))]
bg = tuple(sum(c[k] for c in ring) // len(ring) for k in range(3))
bg_hex = '#%02X%02X%02X' % bg

LEGACY = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
ADAPTIVE = {'mdpi': 108, 'hdpi': 162, 'xhdpi': 216, 'xxhdpi': 324, 'xxxhdpi': 432}

def round_icon(img):
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, img.size[0], img.size[1]), fill=255)
    out = img.convert('RGBA'); out.putalpha(mask); return out

def foreground(n):
    canvas = Image.new('RGB', (n, n), bg)
    s = int(n * 0.74)  # keep the logo inside the adaptive-icon safe zone
    art = src.resize((s, s), Image.LANCZOS)
    f = max(2, int(s * 0.10))
    mask = Image.new('L', (s, s), 0)
    ImageDraw.Draw(mask).rectangle((f, f, s - f, s - f), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(f / 2))
    canvas.paste(art, ((n - s) // 2, (n - s) // 2), mask)
    return canvas

for d in LEGACY:
    folder = os.path.join(RES, 'mipmap-' + d)
    os.makedirs(folder, exist_ok=True)
    legacy = src.resize((LEGACY[d], LEGACY[d]), Image.LANCZOS)
    legacy.save(os.path.join(folder, 'ic_launcher.png'))
    round_icon(legacy).save(os.path.join(folder, 'ic_launcher_round.png'))
    foreground(ADAPTIVE[d]).save(os.path.join(folder, 'ic_launcher_foreground.png'))

os.makedirs(os.path.join(RES, 'values'), exist_ok=True)
with open(os.path.join(RES, 'values', 'ic_launcher_background.xml'), 'w') as fh:
    fh.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">%s</color>\n</resources>\n' % bg_hex)

adaptive_xml = ('<?xml version="1.0" encoding="utf-8"?>\n'
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@color/ic_launcher_background"/>\n'
    '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
    '</adaptive-icon>\n')
v26 = os.path.join(RES, 'mipmap-anydpi-v26')
os.makedirs(v26, exist_ok=True)
for name in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    with open(os.path.join(v26, name), 'w') as fh:
        fh.write(adaptive_xml)
print('icons updated, background', bg_hex)
