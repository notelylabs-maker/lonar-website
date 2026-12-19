"""Usage: python3 tools/images.py raw/photo.jpg assets/images/photos/hero-reels"""
import sys
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
for w in (640, 1080, 1600, 2400):
    if im.width < w and w != 640: continue           # never upscale
    h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(f"{out}-{w}.webp", "WEBP", quality=78, method=6)
    print(f"{out}-{w}.webp  {w}x{h}")
