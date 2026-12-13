"""Replace the default Capacitor launcher icons with the IT Strikers icon."""
import os, shutil
from PIL import Image
base = 'android/app/src/main/res'
sizes = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
src = Image.open('tools/icon-1024.png').convert('RGB')
for d, n in sizes.items():
    folder = os.path.join(base, 'mipmap-' + d)
    os.makedirs(folder, exist_ok=True)
    for name in ('ic_launcher.png', 'ic_launcher_round.png', 'ic_launcher_foreground.png'):
        src.resize((n, n), Image.LANCZOS).save(os.path.join(folder, name))
shutil.rmtree(os.path.join(base, 'mipmap-anydpi-v26'), ignore_errors=True)  # use the PNGs above on every Android version
print('icons updated')
