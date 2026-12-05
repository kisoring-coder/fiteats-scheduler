"""FitEats reel: 'Everyone wants to be healthy / Nobody wants to do hard things' (6 Dec, 11am).
Text hook card -> three crossed-off excuses -> the uncomfortable truth -> convenience flip -> offer -> WhatsApp CTA.
Scene times taken from Scribe word timings of the Ranbir VO."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                sprite, put, SP, bg, GLOW, headline_scaled)
import real2 as R

TOTAL = 32.30
HOOK_T = 2.04
HOOK = ("EVERYONE WANTS", "TO BE HEALTHY")

# (start, headline markup, glow, scene-key)   "" headline = graphic carries the frame
SC = [
 (2.04,  "NOBODY WANTS TO DO [HARD THINGS]",     "neutral", "ghost"),
 (4.20,  "",                                     "red",     "obj"),
 (12.44, "HEALTH ISN'T COMPLICATED",             "neutral", "uncomf"),
 (15.86, "WE EAT UNHEALTHY BECAUSE IT'S",        "red",     "conv"),
 (20.54, "SO WE MADE {HEALTHY} CONVENIENT",      "lime",    "flip"),
 (23.50, "{MONTHLY} SUBSCRIPTION",               "lime",    "offer"),
 (27.62, "NO MORE [UNHEALTHY] CHOICES",          "lime",    "nochoice"),
 (30.30, "MESSAGE US ON {WHATSAPP}",             "lime",    "cta"),
]

CY = 1000
WA = "+91 73391 63082"
# item, excuse, card-in, strike-in
ROWS = (("SUGAR",      "too hard",        4.20,  5.26),
        ("DIET",       "too extreme",     6.20,  7.30),
        ("DISCIPLINE", "too inconvenient", 8.66, 10.92))
RY = (800, 1015, 1230)
CW, CH = 880, 178


def card(d, y, a, outline=(70, 74, 84, 255), fill=DARK):
    x0, x1 = W/2 - CW/2*a, W/2 + CW/2*a
    d.rounded_rectangle((x0, y - CH/2*a, x1, y + CH/2*a), int(30*a), fill=fill,
                        outline=outline, width=max(1, int(5*a)))
    return x0, x1


def draw(cv, d, key, t, t0):
    p = back((t - t0) / 0.42)
    bob = math.sin(t * 2.2) * 6
    def pop(dt): return back((t - t0 - dt) / 0.38)

    if key == "ghost":
        for i, y in enumerate(RY):
            a = back((t - t0 - i*0.16) / 0.40)
            if a > 0:
                card(d, y, a, outline=(56, 60, 70, 255))
    elif key == "obj":
        for (item, excuse, tin, tstrike), y in zip(ROWS, RY):
            a = back((t - tin) / 0.40) if t >= tin else back((t - 2.04 - RY.index(y)*0.16) / 0.40)
            a = clamp(a, 0, 1)
            if a <= 0.02:
                continue
            live = t >= tstrike
            x0, x1 = card(d, y, a, outline=(CORAL + (255,)) if live else (70, 74, 84, 255))
            fi = F("anton", 76)
            d.text((x0 + 54, y), item, font=fi, fill=TXT if not live else GREY, anchor="lm")
            if live:
                s = clamp((t - tstrike) / 0.30)
                tw = d.textlength(item, font=fi)
                d.line([(x0 + 46, y + 4), (x0 + 46 + (tw + 16)*ease(s), y + 4)], fill=CORAL, width=9)
                e = clamp((t - tstrike - 0.18) / 0.32)
                if e > 0:
                    col = tuple(int(DARK[j] + (CORAL[j] - DARK[j])*e) for j in range(3))
                    d.text((x1 - 50, y), excuse, font=F("bold", 46), fill=col, anchor="rm")
    elif key == "uncomf":
        b = back((t - 14.10) / 0.44)
        if b > 0:
            f = F("anton", 124)
            lines = ("IT'S JUST", "UNCOMFORTABLE")
            for i, ln in enumerate(lines):
                yy = CY + 40 + i*146
                sc = max(10, int(124*min(1.0, b)))
                fb = F("anton", sc)
                d.text((W/2 + 7, yy + 8), ln, font=fb, fill=(0, 0, 0), anchor="mm")
                d.text((W/2, yy), ln, font=fb, fill=CORAL, anchor="mm")
            u = clamp((t - 14.90) / 0.45)
            if u > 0:
                uw = 560*ease(u)
                d.rounded_rectangle((W/2 - uw/2, CY + 240, W/2 + uw/2, CY + 252), 6, fill=CORAL)
    elif key == "conv":
        for lab, tin, dy in (("CONVENIENT", 17.94, -70), ("AVAILABLE", 19.46, 100)):
            b = back((t - tin) / 0.40)
            if b <= 0:
                continue
            pw, ph = 620*b, 136*b
            cy = CY + dy
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), int(40*b), fill=CORAL)
            d.text((W/2, cy), lab, font=F("anton", max(10, int(78*b))), fill=INK, anchor="mm")
        a = clamp((t - 18.40) / 0.5)
        if a > 0:
            d.text((W/2, CY + 250), "IT'S THE CLOSEST OPTION", font=F("bold", 44),
                   fill=tuple(int(BG[j] + (GREY[j] - BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "flip":
        for lab, dy, dt in (("CONVENIENT", -70, 0.0), ("AVAILABLE", 100, 0.22)):
            b = back((t - t0 - dt) / 0.40)
            if b <= 0:
                continue
            pw, ph = 620, 136
            cy = CY + dy
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), 40, fill=LIME)
            d.text((W/2, cy), lab, font=F("anton", 78), fill=INK, anchor="mm")
            k = clamp((t - t0 - dt - 0.10) / 0.3)
            if k > 0:
                cx2 = W/2 + pw/2 - 72
                d.line([(cx2 - 26, cy), (cx2 - 6, cy + 20*k)], fill=INK, width=11)
                d.line([(cx2 - 6, cy + 20*k), (cx2 + 30*k, cy - 24*k)], fill=INK, width=11)
        a = clamp((t - t0 - 1.5) / 0.45)
        if a > 0:
            d.text((W/2, CY + 250), "BUT HEALTHY", font=F("bold", 46),
                   fill=tuple(int(BG[j] + (LIME[j] - BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "offer":
        put(cv, "pbowl", W/2, CY + 75 + bob, 1.00*p)
        chips = (("HOMEMADE", -290, 24.06), ("DELIVERED DAILY", 290, 26.14), ("CALORIES COUNTED", 0, 25.02))
        for lab, dx, tin in chips:
            b = back((t - tin) / 0.38)
            if b <= 0:
                continue
            fz = max(10, int(40*b))
            tw = d.textlength(lab, font=F("anton", fz))
            cw2, ch2 = tw + 56*b, 86*b
            cy = CY + 310 if dx == 0 else CY - 190
            d.rounded_rectangle((W/2 + dx - cw2/2, cy - ch2/2, W/2 + dx + cw2/2, cy + ch2/2),
                                int(28*b), fill=LIME)
            d.text((W/2 + dx, cy), lab, font=F("anton", fz), fill=INK, anchor="mm")
    elif key == "nochoice":
        b = pop(0.25)
        if b > 0:
            bw, bh = 700*b, 150*b
            d.rounded_rectangle((W/2 - bw/2, CY - 30 - bh/2, W/2 + bw/2, CY - 30 + bh/2),
                                int(40*b), fill=LIME)
            d.text((W/2, CY - 30), "FITEATS", font=F("anton", max(10, int(92*b))), fill=INK, anchor="mm")
        a = clamp((t - t0 - 1.1)/0.45)
        if a > 0:
            d.text((W/2, CY + 170), "HOMEMADE  ·  HIGH PROTEIN  ·  DAILY", font=F("bold", 42),
                   fill=tuple(int(BG[j] + (TXT[j] - BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "cta":
        b = pop(0.0)
        if b > 0:
            pw, ph = 860*b, 190*b
            cy = CY + 10
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), int(46*b), fill=LIME)
            d.text((W/2, cy - 32*b), "WHATSAPP", font=F("anton", max(10, int(58*b))), fill=INK, anchor="mm")
            d.text((W/2, cy + 42*b), WA, font=F("black", max(10, int(64*b))), fill=INK, anchor="mm")
        a = clamp((t - t0 - 0.6)/0.45)
        if a > 0:
            d.text((W/2, CY + 220), "THIS MONTH'S MENU", font=F("bold", 44),
                   fill=tuple(int(BG[j] + (TXT[j] - BG[j])*a) for j in range(3)), anchor="mm")


def frame(t):
    if t < HOOK_T:
        cv = bg(GLOW["neutral"]).copy(); d = ImageDraw.Draw(cv)
        a = clamp(t/0.14)
        y = H/2 - 110
        for i, line in enumerate(HOOK):
            col = TXT if i == 0 else LIME
            f = F("anton", 132)
            d.text((W/2+7, y+i*168+8), line, font=f, fill=(0, 0, 0), anchor="mm")
            d.text((W/2, y+i*168), line, font=f,
                   fill=tuple(int(BG[j]+(col[j]-BG[j])*a) for j in range(3)), anchor="mm")
        return cv.convert("RGB")

    i = max(j for j, s in enumerate(SC) if s[0] <= t)
    s0, markup, glow, key = SC[i]
    cv = bg(GLOW[glow]).copy(); d = ImageDraw.Draw(cv)
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(t/TOTAL), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "REALITY CHECK", font=F("bold", 30), fill=INK, anchor="mm")
    if markup:
        sc = 0.9 + 0.1*back((t-s0)/0.22)
        him = headline_scaled(markup, round(sc, 2))
        cv.alpha_composite(him, (int((W-him.width)/2), int(490-him.height/2)))
    draw(cv, d, key, t, s0)
    return cv.convert("RGB")


def main():
    b2.build_sprites()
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
