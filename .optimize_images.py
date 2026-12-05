from PIL import Image
from pathlib import Path
import re, base64, io

root = Path("static/picture")

p = root / "gotab.svg"
s = p.read_text(encoding="utf-8")
m = re.search(r"base64,([^\"']+)", s)
im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGBA")
im.thumbnail((160, 160), Image.Resampling.LANCZOS)
b = io.BytesIO()
im.save(b, "PNG", optimize=True, compress_level=9)
data = base64.b64encode(b.getvalue()).decode()
out = (
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {im.width} {im.height}">'
    f'<image width="{im.width}" height="{im.height}" '
    f'xlink:href="data:image/png;base64,{data}"/></svg>'
)
p.write_text(out, encoding="utf-8")

p = root / "wx.webp"
im = Image.open(p).convert("RGBA")
im.thumbnail((640, 640), Image.Resampling.LANCZOS)
im.save(p, "WEBP", lossless=True, method=6)

p = root / "hero-image.png"
im = Image.open(p).convert("RGB")
im.thumbnail((880, 608), Image.Resampling.LANCZOS)
im.quantize(
    colors=128,
    method=Image.Quantize.MEDIANCUT,
    dither=Image.Dither.FLOYDSTEINBERG,
).save(p, "PNG", optimize=True, compress_level=9)
