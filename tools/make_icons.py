#!/usr/bin/env python3
"""Make sharp launcher icons from logo.png. usage: make_icons.py logo.png OUTDIR"""
import os, sys
from PIL import Image, ImageChops, ImageDraw

src = Image.open(sys.argv[1]).convert('RGBA')
if min(src.size) < 432:
    sys.exit('logo.png is too small (need at least 432x432)')

# cut away the white margin, then keep only the round badge
rgb = src.convert('RGB')
diff = ImageChops.difference(rgb, Image.new('RGB', rgb.size, (255, 255, 255)))
box = diff.convert('L').point(lambda v: 255 if v > 24 else 0).getbbox()
logo = src.crop(box)
side = max(logo.size)
logo = logo.resize((side, side), Image.LANCZOS)
mask = Image.new('L', (side * 4, side * 4), 0)
ImageDraw.Draw(mask).ellipse((2, 2, side * 4 - 3, side * 4 - 3), fill=255)
logo.putalpha(mask.resize((side, side), Image.LANCZOS))

def icon(canvas, scale):
    n = round(canvas * scale)
    out = Image.new('RGBA', (canvas, canvas), (0, 0, 0, 0))
    out.alpha_composite(logo.resize((n, n), Image.LANCZOS), ((canvas - n) // 2,) * 2)
    return out

for dpi, k in (('mdpi', 1), ('hdpi', 1.5), ('xhdpi', 2), ('xxhdpi', 3), ('xxxhdpi', 4)):
    d = os.path.join(sys.argv[2], 'res', 'mipmap-%s-v4' % dpi)
    os.makedirs(d, exist_ok=True)
    icon(round(48 * k), 1.0).save(os.path.join(d, 'ic_launcher.png'))
    icon(round(48 * k), 1.0).save(os.path.join(d, 'ic_launcher_round.png'))
    icon(round(108 * k), 0.65).save(os.path.join(d, 'ic_launcher_foreground.png'))
print('icons written')
