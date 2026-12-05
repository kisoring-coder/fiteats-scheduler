"""FitEats reel: 'In 4 weeks it's January again' (5 Dec).
Text hook card, a December-to-January day fill, five crossed-out Januaries, then the offer."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                sprite, put, SP, bg, GLOW, headline_scaled)
import build_emo as E
import bf3
import real2 as R

TOTAL = 15.49
HOOK_T = 1.50
HOOK = ("IN 4 WEEKS", "IT'S JANUARY AGAIN")

SC = [
 (1.50,  "IN 4 WEEKS IT'S {JANUARY} AGAIN", "neutral", "cal"),
 (4.44,  "[5 JANUARIES] OF TRYING",         "red",     "years"),
 (8.05,  "{LOW CALORIE} HIGH PROTEIN",      "lime",    "meal"),
 (13.33, "{SEND} THIS TO SOMEONE",          "lime",    "share"),
]
CY = 1150
YEARS = ("2022", "2023", "2024", "2025", "2026")
cv_ref = [None]


def draw(cv, d, key, t, t0):
    cv_ref[0] = cv
    p = back((t - t0) / 0.42)
    bob = math.sin(t * 2.2) * 6
    def pop(dt): return back((t - t0 - dt) / 0.38)

    if key == "cal":
        s, g = 78, 14
        x0 = W/2 - (7*s + 6*g)/2
        y0 = CY - 190
        n = int(28 * clamp((t - t0) / 1.7))
        for i in range(28):
            x = x0 + (i % 7)*(s+g); y = y0 + (i//7)*(s+g)
            d.rounded_rectangle((x, y, x+s, y+s), 16,
                                fill=LIME if i < n else DARK,
                                outline=(70, 74, 84, 255) if i >= n else None,
                                width=0 if i < n else 4)
        d.text((W/2, y0 - 90), "DECEMBER", font=F("anton", 62), fill=GREY, anchor="mm")
        b = back((t - t0 - 1.75) / 0.42)
        if b > 0:
            pw, ph = 520*b, 140*b
            cy = CY + 330
            d.rounded_rectangle((W/2-pw/2, cy-ph/2, W/2+pw/2, cy+ph/2), int(38*b), fill=LIME)
            d.text((W/2, cy), "JANUARY", font=F("anton", max(10, int(84*b))), fill=INK, anchor="mm")
    elif key == "years":
        bw, bh, gap = 300, 108, 20
        for i, yr in enumerate(YEARS):
            a = back((t - t0 - i*0.52) / 0.36)
            if a <= 0:
                continue
            row, col = divmod(i, 2)
            x = W/2 + (col - 0.5)*(bw + gap) if i < 4 else W/2
            y = CY - 220 + row*(bh + gap)
            sh = 5*math.sin((t - t0)*26 + i) if (t - t0 - i*0.52) < 0.5 else 0
            d.rounded_rectangle((x-bw/2*a+sh, y-bh/2*a, x+bw/2*a+sh, y+bh/2*a), int(22*a),
                                fill=DARK, outline=CORAL+(255,), width=5)
            d.text((x+sh, y), "JAN " + yr, font=F("anton", max(10, int(54*a))), fill=GREY, anchor="mm")
            m = 26
            d.line([(x-bw/2+m+sh, y-bh/2+m*0.5), (x+bw/2-m+sh, y+bh/2-m*0.5)], fill=CORAL, width=8)
        b = back((t - t0 - 2.75) / 0.4)
        if b > 0:
            d.rounded_rectangle((W/2-bw/2*b, CY+210-bh/2*b, W/2+bw/2*b, CY+210+bh/2*b), int(22*b),
                                fill=DARK, outline=LIME+(255,), width=6)
            d.text((W/2, CY+210), "JAN 2027", font=F("anton", max(10, int(58*b))), fill=LIME, anchor="mm")
    elif key == "meal":
        put(cv, "pbowl", W/2, CY+20+bob, 1.3*p)
        chips = (("LOW CALORIE", -300, 0.45), ("HIGH PROTEIN", 300, 0.75), ("COUNTED", 0, 1.05))
        for lab, dx, dt in chips:
            b = pop(dt)
            if b <= 0:
                continue
            cw, ch = 300*b, 86*b
            cy = CY + 280 if dx == 0 else CY - 250
            d.rounded_rectangle((W/2+dx-cw/2, cy-ch/2, W/2+dx+cw/2, cy+ch/2), int(28*b), fill=LIME)
            d.text((W/2+dx, cy), lab, font=F("anton", max(10, int(42*b))), fill=INK, anchor="mm")
        a = clamp((t - t0 - 1.6)/0.4)
        if a > 0:
            fb = F("black", 110)
            tw = d.textlength("FitEats", font=fb)
            d.text((W/2, CY+430), "FitEats", font=fb,
                   fill=tuple(int(BG[i]+(TXT[i]-BG[i])*a) for i in range(3)), anchor="mm")
            d.ellipse((W/2+tw/2+6, CY+446, W/2+tw/2+34, CY+474), fill=LIME)
    elif key == "share":
        b = pop(0.0)
        aw = 260*b
        cx, cy = W/2, CY - 30
        d.line([(cx-aw, cy), (cx+aw*0.55, cy)], fill=LIME, width=int(26*b))
        d.polygon([(cx+aw, cy), (cx+aw*0.40, cy-86*b), (cx+aw*0.40, cy+86*b)], fill=LIME)
        a2 = clamp((t-t0-0.5)/0.4)
        if a2 > 0:
            d.text((W/2, CY+150), "WHO SAYS IT EVERY JANUARY", font=F("bold", 44),
                   fill=tuple(int(BG[j]+(GREY[j]-BG[j])*a2) for j in range(3)), anchor="mm")
        put(cv, "bio", W/2, CY+330, back((t-t0-0.7)/0.4)*1.25*(1+0.035*math.sin(t*6)))


def frame(t):
    if t < HOOK_T:
        cv = bg(GLOW["neutral"]).copy(); d = ImageDraw.Draw(cv)
        a = clamp(t/0.14)
        y = H/2 - 110
        for i, line in enumerate(HOOK):
            col = TXT if i == 0 else LIME
            f = F("anton", 150 if i == 0 else 112)
            d.text((W/2+7, y+i*180+8), line, font=f, fill=(0, 0, 0), anchor="mm")
            d.text((W/2, y+i*180), line, font=f,
                   fill=tuple(int(BG[j]+(col[j]-BG[j])*a) for j in range(3)), anchor="mm")
        return cv.convert("RGB")

    i = max(j for j, s in enumerate(SC) if s[0] <= t)
    s0, markup, glow, key = SC[i]
    cv = bg(GLOW[glow]).copy(); d = ImageDraw.Draw(cv); cv_ref[0] = cv
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(t/TOTAL), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "REALITY CHECK", font=F("bold", 30), fill=INK, anchor="mm")
    sc = 0.9 + 0.1*back((t-s0)/0.22)
    him = headline_scaled(markup, round(sc, 2))
    cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
    draw(cv, d, key, t, s0)
    return cv.convert("RGB")


def main():
    b2.build_sprites(); E.build()
    SP.update(pbowl=R.protein_bowl_real())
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
