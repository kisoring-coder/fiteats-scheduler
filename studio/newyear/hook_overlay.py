"""Transparent overlay frames for the avatar hook segment."""
import os, sys
sys.path[:0] = [os.path.abspath(p) for p in (".", "../bfast")]
from PIL import Image, ImageDraw
from b2 import W, H, FPS, LIME, INK, TXT, F, clamp, ease

HOOK_LEN = 5.40
GRAND = 30.10
os.makedirs("ov", exist_ok=True)
n = int(HOOK_LEN * FPS)
for i in range(n):
    t = i / FPS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # scrim behind the lower text so it reads over any shirt tone
    sc = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); sd = ImageDraw.Draw(sc)
    for y in range(420):
        sd.line([(0, y), (W, y)], fill=(16, 17, 21, int(150 * (y / 419) ** 1.4)))
    im.alpha_composite(sc, (0, 980))
    d.rounded_rectangle((60, 214, W - 60, 224), 5, fill=(49, 53, 57, 220))
    d.rounded_rectangle((60, 214, 60 + (W - 120) * clamp(t / GRAND), 224), 5, fill=LIME + (255,))
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME + (255,))
    d.text((220, 284), "FITEATS 2027", font=F("bold", 30), fill=INK + (255,), anchor="mm")
    a = clamp((t - 0.25) / 0.35)
    if a > 0:
        for k, (line, col) in enumerate((("NEW YEAR.", TXT), ("NEW YOU?", LIME))):
            y = 1100 + k * 118
            f = F("anton", 104)
            d.text((W / 2 + 6, y + 7), line, font=f, fill=(0, 0, 0, int(220 * a)), anchor="mm")
            d.text((W / 2, y), line, font=f, fill=col + (int(255 * a),), anchor="mm")
    im.save(f"ov/{i:04d}.png")
print(n, "overlay frames")
