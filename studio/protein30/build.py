"""FitEats ad: 'Under 10g' - graphics sections B and D.
A = HeyGen avatar hook, C = reused mid.mp4. This renders only the graphics."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                put, SP, bg, GLOW, headline_scaled)
import build_emo as E
import real2 as R

HOLD = 0.0          # no silent hold; card runs for the length of its line
SEG = {"B": 8.23 + HOLD, "D": 3.67}
CY = 1150
DECADES = ("30s", "40s", "50s", "60s")


def chrome(cv, d, t, total, offset):
    g = (offset + t) / 22.30
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(g), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "REALITY CHECK", font=F("bold", 30), fill=INK, anchor="mm")


def seg_b(t):
    """After 30 you lose 3-5% a decade; protein slows it."""
    glow = "red" if t < 5.30 + HOLD else "lime"
    cv = bg(GLOW[glow]).copy(); d = ImageDraw.Draw(cv)
    chrome(cv, d, t, SEG["B"], 5.12)

    if t < 2.70:
        him = headline_scaled("AFTER AGE [30]", 0.9 + 0.1*back(t/0.22))
        cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
        # age markers with the true cumulative loss, no bar heights to mislead
        bw, gap = 206, 24
        x0 = W/2 - (4*bw + 3*gap)/2
        cums = ("0%", "-4%", "-8%", "-12%")
        for i, lab in enumerate(DECADES):
            a = back((t - i*0.40)/0.34)
            if a <= 0:
                continue
            x = x0 + i*(bw+gap)
            cy = CY + 40
            hgt = 230*a
            col = LIME if i == 0 else CORAL
            d.rounded_rectangle((x, cy-hgt/2, x+bw, cy+hgt/2), int(26*a),
                                fill=DARK, outline=col+(255,), width=6)
            d.text((x+bw/2, cy-34), lab, font=F("anton", max(10, int(54*a))), fill=GREY, anchor="mm")
            d.text((x+bw/2, cy+40), cums[i], font=F("anton", max(10, int(62*a))), fill=col, anchor="mm")
        if t > 1.9:
            d.text((W/2, CY+260), "MUSCLE MASS, CUMULATIVE", font=F("bold", 38), fill=GREY, anchor="mm")
    elif t < 5.30 + HOLD:
        u = t - 2.70
        him = headline_scaled("[-3 TO 5%] EVERY DECADE", 0.9 + 0.1*back(u/0.22))
        cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
        # real citation card, sized and paced to be paused and read
        a = clamp(u/0.34)
        rise = (1 - ease(clamp(u/0.5))) * 70
        cw, ch = 950, 712
        x0, y0 = W/2 - cw/2, CY - 230 + rise
        card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, cw, ch), 28, fill=(246, 245, 241, int(255*a)))
        cd.rounded_rectangle((0, 0, cw, 12), 6, fill=LIME + (int(255*a),))
        ink = (22, 22, 26, int(255*a))
        sub = (112, 114, 122, int(255*a))
        hl = (198, 242, 78, int(235*a))
        cd.text((44, 58), "NIH NEWS IN HEALTH", font=F("bold", 28), fill=sub)
        cd.text((44, 112), "Slowing Sarcopenia:", font=F("black", 44), fill=ink)
        cd.text((44, 166), "Keep Your Muscles Healthy as You Age", font=F("black", 44), fill=ink)
        cd.rounded_rectangle((40, 234, cw-40, 320), 14, fill=hl)
        cd.text((64, 277), "\u201cWe lose about 3\u20135% every 10 years.\u201d",
                font=F("bold", 38), fill=(20, 22, 18, int(255*a)), anchor="lm")
        cd.line([(44, 368), (cw-44, 368)], fill=(214, 212, 205, int(255*a)), width=3)
        cd.text((44, 410), "HARVARD HEALTH PUBLISHING", font=F("bold", 28), fill=sub)
        cd.text((44, 464), "Preserve your muscle mass", font=F("black", 44), fill=ink)
        cd.rounded_rectangle((40, 532, cw-40, 618), 14, fill=hl)
        cd.text((64, 575), "\u201c...as much as 3% to 5% per decade.\u201d",
                font=F("bold", 38), fill=(20, 22, 18, int(255*a)), anchor="lm")
        cd.text((44, 662), "Age-related muscle loss is called sarcopenia.",
                font=F("bold", 30), fill=sub)
        cv.alpha_composite(card, (int(x0), int(y0)))
        if u > 0.85:
            b = clamp((u-0.85)/0.35)
            pulse = 0.72 + 0.28*(0.5 + 0.5*math.sin((u-0.85)*4.2))
            k = b*pulse
            d.text((W/2, CY + 545), "PAUSE TO READ", font=F("anton", 46),
                   fill=tuple(int(BG[j]+(LIME[j]-BG[j])*k) for j in range(3)), anchor="mm")
    else:
        u = t - (5.30 + HOLD)
        him = headline_scaled("{PROTEIN} SLOWS IT DOWN", 0.9 + 0.1*back(u/0.22))
        cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
        put(cv, "pbowl", W/2, CY+30+math.sin(t*2.2)*6, 1.25*back(u/0.42))
        b = back((u-0.9)/0.42)
        if b > 0:
            pw, ph = 860*b, 120*b
            cy = CY + 300
            d.rounded_rectangle((W/2-pw/2, cy-ph/2, W/2+pw/2, cy+ph/2), int(34*b), fill=LIME)
            d.text((W/2, cy), "EVEN JUST TO KEEP WHAT YOU HAVE",
                   font=F("anton", max(10, int(46*b))), fill=INK, anchor="mm")
    return cv.convert("RGB")


def seg_d(t):
    """No time to cook? Order from FitEats. Link in bio."""
    cv = bg(GLOW["lime"]).copy(); d = ImageDraw.Draw(cv)
    chrome(cv, d, t, SEG["D"], 18.63)
    him = headline_scaled("NO TIME TO [COOK]?", 0.9 + 0.1*back(t/0.22))
    cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
    a = clamp((t-0.35)/0.4)
    fb = F("black", 150)
    tw = d.textlength("FitEats", font=fb)
    d.text((W/2+6, CY-40+8), "FitEats", font=fb, fill=(0, 0, 0), anchor="mm")
    d.text((W/2, CY-40), "FitEats", font=fb,
           fill=tuple(int(BG[i]+(TXT[i]-BG[i])*a) for i in range(3)), anchor="mm")
    d.ellipse((W/2+tw/2+6, CY-18, W/2+tw/2+40, CY+16), fill=LIME)
    if t > 0.75:
        d.text((W/2, CY+90), "30g+ PROTEIN · CALORIES COUNTED · CHENNAI",
               font=F("bold", 32), fill=GREY, anchor="mm")
    put(cv, "bio", W/2, CY+280, back((t-1.0)/0.45)*1.15*(1+0.035*math.sin(t*6)))
    return cv.convert("RGB")


FN = {"B": seg_b, "D": seg_d}


def render(key):
    dur, fn = SEG[key], FN[key]
    out = f"seg{key}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
        p.stdin.write(fn(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print(out, "done")


def main():
    b2.build_sprites(); E.build()
    SP.update(pbowl=R.protein_bowl_real())
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        shots = [("B", 0.8), ("B", 2.0), ("B", 3.4), ("B", 4.9), ("B", 6.0), ("B", 7.6), ("D", 0.6), ("D", 2.2), ("D", 3.4)]
        ims = [FN[k](s) for k, s in shots]
        cols = 5; rows = (len(ims)+cols-1)//cols
        tw, th = 324, 576
        sh = Image.new("RGB", (cols*tw, rows*th), (10, 10, 12))
        for k, im in enumerate(ims):
            sh.paste(im.resize((tw, th)), ((k % cols)*tw, (k//cols)*th))
        sh.save("contact.jpg", quality=92); print("contact.jpg")
        return
    render("B"); render("D")


if __name__ == "__main__":
    main()
