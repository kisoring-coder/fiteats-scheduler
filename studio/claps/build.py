"""FitEats: 'Nobody claps for a counted lunch' - kinetic type, no voice, music bed.
Original copy in FitEats voice; the source post was someone else's words."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back")]
from PIL import Image, ImageDraw
import b2
from b2 import W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, INK, F, clamp, ease, back, put, SP, bg, GLOW

TOTAL = 21.0

# (start, [(text, size, colour, dy)], hold)
BEATS = [
 (0.6,  [("Nobody claps for a", 94, "w", 0), ("counted lunch.", 116, "l", 134)]),
 (3.0,  [("Nobody sees the alarm", 92, "w", 0), ("at six.", 116, "l", 134)]),
 (5.4,  [("Nobody notices the samosa", 80, "w", 0), ("you didn't eat at four.", 98, "l", 124)]),
 (8.2,  [("Then one day your shirt", 88, "w", 0), ("fits differently.", 108, "l", 130)]),
 (11.0, [("And suddenly everyone", 88, "w", 0), ("wants the secret.", 108, "c", 130)]),
 (13.9, [("There isn't one.", 152, "l", 0)]),
 (16.1, [("You just kept doing", 92, "w", 0), ("the boring thing after", 92, "w", 118),
         ("everyone else stopped.", 92, "l", 118)]),
 (18.6, [("__CTA__", 0, "w", 0)]),
]
COL = {"w": TXT, "l": LIME, "c": CORAL}


def vignette():
    v = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(v)
    for i in range(60):
        k = i / 60
        d.rounded_rectangle((-200 + 260*k, -200 + 460*k, W + 200 - 260*k, H + 200 - 460*k),
                            400, outline=int(5*(1-k)))
    return v


VIG = vignette()


def frame(t):
    cv = Image.new("RGB", (W, H), BG)
    base = Image.new("RGB", (W, H), (4, 4, 5))
    cv = Image.composite(base, cv, VIG)
    d = ImageDraw.Draw(cv)
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(44, 47, 52))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(t/TOTAL), 224), 5, fill=LIME)

    # which beat is live
    idx = max((j for j, b in enumerate(BEATS) if b[0] <= t), default=-1)
    if idx < 0:
        return cv
    t0, lines = BEATS[idx]
    nxt = BEATS[idx+1][0] if idx+1 < len(BEATS) else TOTAL
    out = clamp((t - (nxt - 0.42)) / 0.42) if idx+1 < len(BEATS) else 0.0

    if lines[0][0] == "__CTA__":
        a = clamp((t - t0)/0.5)
        fb = F("black", 150)
        tw = d.textlength("FitEats", font=fb)
        d.text((W/2+6, H/2-150+8), "FitEats", font=fb, fill=(0, 0, 0), anchor="mm")
        d.text((W/2, H/2-150), "FitEats", font=fb,
               fill=tuple(int(BG[i]+(TXT[i]-BG[i])*a) for i in range(3)), anchor="mm")
        d.ellipse((W/2+tw/2+6, H/2-132, W/2+tw/2+40, H/2-98), fill=LIME)
        if t - t0 > 0.35:
            b = back((t-t0-0.35)/0.45)
            d.text((W/2, H/2-30), "High-protein lunch, calories counted.",
                   font=F("bold", 38), fill=GREY, anchor="mm")
            pw, ph = 620*b, 112*b
            cy = H/2 + 110
            d.rounded_rectangle((W/2-pw/2, cy-ph/2, W/2+pw/2, cy+ph/2), int(40*b), fill=LIME)
            d.text((W/2, cy), "LINK IN BIO", font=F("anton", max(10, int(54*b))), fill=INK, anchor="mm")
        return cv

    total_h = sum(l[3] for l in lines)
    y0 = H/2 - total_h/2 - 20
    off = 0
    for i, (txt, size, ck, dy) in enumerate(lines):
        off += dy
        a = clamp((t - t0 - i*0.45)/0.5)
        if a <= 0:
            continue
        a *= (1 - out)
        slide = (1 - ease(clamp((t - t0 - i*0.45)/0.6))) * 46
        col = COL[ck]
        y = y0 + off + slide
        f = F("anton", size)
        d.text((W/2+5, y+7), txt, font=f, fill=(0, 0, 0), anchor="mm")
        d.text((W/2, y), txt, font=f,
               fill=tuple(int(BG[j]+(col[j]-BG[j])*a) for j in range(3)), anchor="mm")
    return cv


def main():
    b2.build_sprites()
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(s)) for s in sys.argv[2:]]
        n = len(ims); cols = 5; rows = (n+cols-1)//cols
        tw, th = 324, 576
        sh = Image.new("RGB", (cols*tw, rows*th), (10, 10, 12))
        for k, im in enumerate(ims):
            sh.paste(im.resize((tw, th)), ((k % cols)*tw, (k//cols)*th))
        sh.save("contact.jpg", quality=92); print("contact.jpg", n)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "silent.mp4"],
                         stdin=subprocess.PIPE)
    for i in range(int(TOTAL*FPS)):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print("silent.mp4 done")


if __name__ == "__main__":
    main()
