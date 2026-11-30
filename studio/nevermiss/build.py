"""FitEats reel: 'Never miss twice' (30 Nov). Reality Check style, b2 engine.
Text hook card holds the first 1.45s, then a breaking 7-day streak grid carries the story."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                sprite, put, SP, bg, GLOW, headline_scaled)
import build_emo as E
import bf3
import real2 as R

TOTAL = 23.60
HOOK_T = 1.45           # text hook card holds until here
HOOK = ("NOBODY QUITS", "ON DAY 1")

SC = [
 (1.45,  "YOU DIDN'T [QUIT]",              "neutral", "quit"),
 (2.01,  "YOU MISSED [ONE DAY]",           "red",     "day1"),
 (3.29,  "THEN [THE NEXT]",                "red",     "day2"),
 (4.42,  "{FOUR WORDS} SAVE IT",           "lime",    "fourwords"),
 (6.37,  "MISSING ONCE = [A MISTAKE]",     "red",     "once"),
 (8.52,  "MISSING TWICE = [A DECISION]",   "red",     "twice"),
 (10.80, "{NEVER MISS TWICE}",             "lime",    "never"),
 (12.46, "THE MEAL WE MISS TWICE",         "neutral", "whichmeal"),
 (14.10, "IS [LUNCH]",                     "red",     "lunch"),
 (15.27, "IT NEEDS A [GOOD MORNING]",      "red",     "morning"),
 (17.41, "UNLESS IT {JUST ARRIVES}",       "lime",    "arrives"),
 (19.53, "{30g PROTEIN}",                  "lime",    "protein"),
 (20.92, "{COUNTED}",                      "lime",    "counted"),
 (21.64, "AT YOUR {DESK}",                 "lime",    "desk"),
 (22.67, "TAP {LINK IN BIO}",              "lime",    "cta"),
]
CY = 1180
DAYS = ("M", "T", "W", "T", "F", "S", "S")


def streak(d, t, t0, filled, missed, cx=W/2, cy=None, bw=112, gap=20, stagger=0.05):
    """7-box week. filled = indexes ticked lime, missed = indexes struck coral."""
    cy = CY if cy is None else cy
    total = 7*bw + 6*gap
    x0 = cx - total/2
    for i in range(7):
        a = clamp((t - t0 - i*stagger)/0.22)
        if a <= 0:
            continue
        x = x0 + i*(bw+gap)
        box = (x, cy-bw/2, x+bw, cy+bw/2)
        if i in missed:
            sh = 6*math.sin((t-t0)*34 + i)          # the miss jitters
            box = (box[0]+sh, box[1], box[2]+sh, box[3])
            d.rounded_rectangle(box, 22, fill=DARK, outline=CORAL+(int(255*a),), width=7)
            m = bw*0.22
            d.line([(box[0]+m, box[1]+m), (box[2]-m, box[3]-m)], fill=CORAL, width=11)
            d.line([(box[2]-m, box[1]+m), (box[0]+m, box[3]-m)], fill=CORAL, width=11)
        elif i in filled:
            d.rounded_rectangle(box, 22, fill=tuple(int(DARK[j]+(LIME[j]-DARK[j])*a) for j in range(3)))
            put(cv_ref[0], "check", x+bw/2, cy, 0.30*back(a))
        else:
            d.rounded_rectangle(box, 22, fill=DARK, outline=(72, 76, 86, 255), width=5)
            d.text((x+bw/2, cy), DAYS[i], font=F("bold", 40), fill=GREY, anchor="mm")


def hook_card(t):
    """Full-bleed text hook. Readable in under a second, works muted."""
    cv = bg(GLOW["neutral"]).copy()
    d = ImageDraw.Draw(cv)
    a = clamp(t/0.14)
    f = F("anton", 164)
    y = H/2 - 120
    for i, line in enumerate(HOOK):
        col = TXT if i == 0 else LIME
        d.text((W/2+7, y+i*190+8), line, font=f, fill=(0, 0, 0), anchor="mm")
        d.text((W/2, y+i*190), line, font=f,
               fill=tuple(int(BG[j]+(col[j]-BG[j])*a) for j in range(3)), anchor="mm")
    # a single ticked box under the line: the day that did happen
    if t > 0.55:
        b = back((t-0.55)/0.35)
        x, yy, s = W/2, y+430, 120*b
        d.rounded_rectangle((x-s/2, yy-s/2, x+s/2, yy+s/2), 24, fill=LIME)
        put(cv, "check", x, yy, 0.32*b)
    return cv


cv_ref = [None]


def draw(cv, d, key, t, t0):
    cv_ref[0] = cv
    p = back((t-t0)/0.42)
    bob = math.sin(t*2.2)*6
    def pop(dt): return back((t-t0-dt)/0.38)

    if key == "quit":
        put(cv, "you", W/2, CY-170, pop(0.0))
        put(cv, "cross", W/2, CY+60, 1.05*pop(0.18), 0.85)
    elif key == "day1":
        streak(d, t, t0, filled={0}, missed=set())
    elif key == "day2":
        streak(d, t, t0, filled={0}, missed={1}, stagger=0.0)
        if t-t0 > 0.5:
            d.text((W/2, CY+200), "and you never came back", font=F("bold", 42), fill=GREY, anchor="mm")
    elif key == "fourwords":
        for i in range(4):
            b = back((t-t0-i*0.16)/0.34)
            if b <= 0: continue
            x = W/2 - 390 + i*260
            d.rounded_rectangle((x-108*b, CY-74*b, x+108*b, CY+74*b), 20, fill=DARK, outline=LIME+(255,), width=6)
    elif key == "once":
        streak(d, t, t0, filled={0, 2, 3}, missed={1}, stagger=0.03)
        d.text((W/2, CY+210), "MISTAKE", font=F("anton", 86), fill=CORAL, anchor="mm")
    elif key == "twice":
        streak(d, t, t0, filled={0}, missed={1, 2}, stagger=0.03)
        a = clamp((t-t0-0.5)/0.3)
        d.text((W/2, CY+210), "DECISION", font=F("anton", 86),
               fill=tuple(int(BG[j]+(CORAL[j]-BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "never":
        streak(d, t, t0, filled={0, 2, 3, 4, 5, 6}, missed={1}, stagger=0.04, cy=CY-40)
        b = back((t-t0-0.45)/0.4)
        if b > 0:
            w, h = 820*b, 168*b
            d.rounded_rectangle((W/2-w/2, CY+160-h/2, W/2+w/2, CY+160+h/2), 44, fill=LIME)
            d.text((W/2, CY+160), "NEVER MISS TWICE", font=F("anton", max(12, int(96*b))), fill=INK, anchor="mm")
    elif key == "whichmeal":
        labs = (("BREAKFAST", "idli"), ("LUNCH", "pbowl"), ("DINNER", "idli"))
        for i, (lab, spr) in enumerate(labs):
            b = back((t-t0-i*0.2)/0.35)
            if b <= 0: continue
            x = W/2 - 330 + i*330
            put(cv, spr, x, CY-30+bob, (1.05 if spr == "pbowl" else 1.5)*b)
            d.text((x, CY+180), lab, font=F("bold", 36), fill=GREY, anchor="mm")
    elif key == "lunch":
        put(cv, "idli", W/2-330, CY-30, 1.5, 0.18)
        put(cv, "idli", W/2+330, CY-30, 1.5, 0.18)
        put(cv, "pbowl", W/2, CY-30+bob, 1.25*p)
        put(cv, "spark", W/2-250, CY-200, 0.8*pop(0.3))
        put(cv, "spark", W/2+260, CY-150, 0.8*pop(0.45))
    elif key == "morning":
        put(cv, "alarm", W/2-230, CY-20+bob, 1.0*p)
        d.text((W/2+40, CY-20), "→", font=F("anton", 120), fill=GREY, anchor="mm")
        put(cv, "pbowl", W/2+300, CY-20, 0.9*pop(0.3), 0.35)
        put(cv, "cross", W/2+300, CY-20, 0.85*pop(0.75), 0.9)
    elif key == "arrives":
        drop = clamp((t-t0)/0.55)
        put(cv, "desk", W/2-40, CY+130, 1.15)
        put(cv, "pbowl", W/2+205, CY-330 + 300*ease(drop) + bob, 0.52)
        put(cv, "check", W/2+330, CY+90, 0.5*pop(0.7))
    elif key == "protein":
        put(cv, "pbowl", W/2, CY+70+bob, 1.2*p)
        g = min(30, int(30*clamp((t-t0)/0.75)))
        d.rounded_rectangle((W/2-190, CY-250, W/2+190, CY-130), 28, fill=LIME)
        d.text((W/2, CY-190), f"{g}g", font=F("anton", 92), fill=INK, anchor="mm")
    elif key == "counted":
        put(cv, "pbowl", W/2, CY+70, 1.2, 0.85)
        put(cv, "check", W/2, CY-70, 1.1*pop(0.0))
    elif key == "desk":
        put(cv, "desk", W/2-40, CY+120, 1.2*p)
        put(cv, "pbowl", W/2+200, CY-40+bob, 0.55*pop(0.25))
    elif key == "cta":
        a = clamp((t-t0)/0.3); fb = F("black", 150)
        tw = d.textlength("FitEats", font=fb)
        d.text((W/2+6, CY-200+8), "FitEats", font=fb, fill=(0, 0, 0), anchor="mm")
        d.text((W/2, CY-200), "FitEats", font=fb,
               fill=tuple(int(BG[i]+(TXT[i]-BG[i])*a) for i in range(3)), anchor="mm")
        d.ellipse((W/2+tw/2+6, CY-180, W/2+tw/2+40, CY-146), fill=LIME)
        d.text((W/2, CY-90), "HIGH-PROTEIN LUNCH · CALORIES COUNTED · CHENNAI",
               font=F("bold", 30), fill=GREY, anchor="mm")
        put(cv, "bio", W/2, CY+70, back((t-t0-0.3)/0.4)*(1+0.035*math.sin(t*6)))


def build():
    b2.build_sprites()
    E.build()
    SP.update(pbowl=R.protein_bowl_real(), desk=R.desk_real(), alarm=R.alarm_real(hour=7),
              you=b2.pill("YOU", DARK, fg=TXT, size=64), spark=b2.sparkle())


def frame(t):
    if t < HOOK_T:
        return hook_card(t).convert("RGB")
    i = max(j for j, s in enumerate(SC) if s[0] <= t)
    s0, markup, glow, key = SC[i]
    cv = bg(GLOW[glow]).copy()
    d = ImageDraw.Draw(cv)
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(t/TOTAL), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "REALITY CHECK", font=F("bold", 30), fill=INK, anchor="mm")
    sc = 0.9 + 0.1*back((t-s0)/0.22)
    him = headline_scaled(markup, round(sc, 2))
    cv.alpha_composite(him, (int((W-him.width)/2), int(640-him.height/2+40)))
    draw(cv, d, key, t, s0)
    return cv.convert("RGB")


def main():
    build()
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(s)) for s in sys.argv[2:]]
        n = len(ims); cols = 5; rows = (n+cols-1)//cols
        tw, th = 324, 576
        sheet = Image.new("RGB", (cols*tw, rows*th), (10, 10, 12))
        for k, im in enumerate(ims):
            sheet.paste(im.resize((tw, th)), ((k % cols)*tw, (k//cols)*th))
        sheet.save("contact.jpg", quality=92)
        print("contact.jpg", n, "stills")
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "silent.mp4"],
                         stdin=subprocess.PIPE)
    for i in range(int(TOTAL*FPS)):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
    print("silent.mp4 done")


if __name__ == "__main__":
    main()
