"""FitEats reel: 'How to lose belly fat in 3 months' (30 Nov).
Text hook card, then six items tracked on a persistent 6-box strip where #6 stays
masked as '?' until it is revealed. Item 4 is re-lit on the CTA to drive the rewatch."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in ("../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                sprite, put, SP, bg, GLOW, headline_scaled)
import build_emo as E
import bf3
import real2 as R

TOTAL = 36.83
HOOK_T = 2.00
HOOK = ("LOSE BELLY FAT", "IN 3 MONTHS")

SC = [
 (2.00,  "{#6} DECIDES IT",                 "neutral", "loop",   None),
 (5.36,  "CUT THE [ALCOHOL]",               "red",     "i1",     1),
 (8.63,  "EAT IN A {CALORIE DEFICIT}",      "lime",    "i2",     2),
 (12.91, "{INCLINE WALK}",                  "lime",    "i3",     3),
 (17.93, "{PROTEIN} EVERY MEAL",            "lime",    "i4",     4),
 (21.57, "{QUALITY SLEEP}",                 "lime",    "i5",     5),
 (25.71, "BE [PATIENT]",                    "red",     "i6",     6),
 (29.18, "NOT IN [ONE DAY]",                "red",     "oneday", 6),
 (32.44, "{NUMBER FOUR} IS ON US",          "lime",    "cta",    4),
]
CY = 1130
STRIP_Y = 1640
ICONS = ("", "1", "2", "3", "4", "5", "6")
cv_ref = [None]


def strip(d, t, cur, revealed6, all_done=False):
    """Six numbered boxes. Past = ticked, current = lime, #6 hidden until revealed."""
    bw, gap = 136, 18
    total = 6*bw + 5*gap
    x0 = W/2 - total/2
    for i in range(1, 7):
        x = x0 + (i-1)*(bw+gap)
        box = (x, STRIP_Y-bw/2, x+bw, STRIP_Y+bw/2)
        hidden = (i == 6 and not revealed6)
        if i == cur:
            s = 1 + 0.045*math.sin(t*5)
            cx, cy = x+bw/2, STRIP_Y
            b2_box = (cx-bw/2*s, cy-bw/2*s, cx+bw/2*s, cy+bw/2*s)
            d.rounded_rectangle(b2_box, 26, fill=LIME)
            d.text((cx, cy), ICONS[i], font=F("anton", 72), fill=INK, anchor="mm")
        elif hidden:
            d.rounded_rectangle(box, 26, fill=DARK, outline=(92, 96, 108, 255), width=5)
            d.text((x+bw/2, STRIP_Y), "?", font=F("anton", 72), fill=GREY, anchor="mm")
        elif i < cur or all_done:
            d.rounded_rectangle(box, 26, fill=DARK, outline=LIME+(140,), width=4)
            put(cv_ref[0], "check", x+bw/2, STRIP_Y, 0.30)
        else:
            d.rounded_rectangle(box, 26, fill=DARK, outline=(72, 76, 86, 255), width=5)
            d.text((x+bw/2, STRIP_Y), ICONS[i], font=F("anton", 66), fill=GREY, anchor="mm")


def bottle(w=300, h=470):
    def fn(d, k, im):
        d.rounded_rectangle((110*k, 20*k, 190*k, 150*k), int(16*k), fill=(78, 122, 84, 255), outline=OUT+(255,), width=int(5*k))
        d.rounded_rectangle((60*k, 150*k, 240*k, (h-20)*k), int(34*k), fill=(96, 148, 100, 255), outline=OUT+(255,), width=int(5*k))
        d.rounded_rectangle((84*k, 250*k, 216*k, (h-48)*k), int(18*k), fill=(188, 214, 180, 90))
        d.rounded_rectangle((70*k, 300*k, 230*k, 390*k), int(10*k), fill=(238, 232, 214, 255))
    return sprite(w, h, fn)


def incline(w=620, h=400):
    def fn(d, k, im):
        d.line([(40*k, (h-50)*k), ((w-40)*k, 70*k)], fill=(86, 92, 104, 255), width=int(24*k))
        d.polygon([(40*k, (h-50)*k), ((w-40)*k, 70*k), ((w-40)*k, (h-50)*k)], fill=(52, 56, 66, 120))
        bx, by = 250, 150
        skin = (214, 160, 120, 255); shirt = LIME + (255,)
        d.ellipse(((bx-30)*k, (by-128)*k, (bx+30)*k, (by-68)*k), fill=skin, outline=OUT+(255,), width=int(4*k))
        d.line([((bx-6)*k, (by-62)*k), ((bx+8)*k, (by+10)*k)], fill=shirt, width=int(30*k))
        d.line([(bx*k, (by+6)*k), ((bx-42)*k, (by+78)*k)], fill=(60, 72, 110, 255), width=int(20*k))
        d.line([(bx*k, (by+6)*k), ((bx+46)*k, (by+70)*k)], fill=(60, 72, 110, 255), width=int(20*k))
        d.line([(bx*k, (by-44)*k), ((bx+52)*k, (by-8)*k)], fill=shirt, width=int(16*k))
    return sprite(w, h, fn)


def moon(size=340):
    def fn(d, k, im):
        c = size/2
        d.ellipse(((c-120)*k, (c-120)*k, (c+120)*k, (c+120)*k), fill=(240, 232, 190, 255), outline=OUT+(255,), width=int(5*k))
        d.ellipse(((c-70)*k, (c-152)*k, (c+180)*k, (c+98)*k), fill=BG+(255,))
    return sprite(size, size, fn)


def build():
    b2.build_sprites()
    E.build()
    SP.update(pbowl=R.protein_bowl_real(), bottle=bottle(), incline=incline(), moon=moon(),
              clock=b2.clock(), egg=bf3.egg(half=True), spark=b2.sparkle())


def draw(cv, d, key, t, t0):
    cv_ref[0] = cv
    p = back((t-t0)/0.42)
    bob = math.sin(t*2.2)*6
    def pop(dt): return back((t-t0-dt)/0.38)

    if key == "loop":
        s = 1 + 0.05*math.sin(t*4)
        d.text((W/2+8, CY+8), "6", font=F("anton", int(300*s)), fill=(0, 0, 0), anchor="mm")
        d.text((W/2, CY), "6", font=F("anton", int(300*s)), fill=LIME, anchor="mm")
        if t-t0 > 0.7:
            a = clamp((t-t0-0.7)/0.4)
            d.text((W/2, CY+230), "STAY TILL THE END", font=F("bold", 46),
                   fill=tuple(int(BG[j]+(GREY[j]-BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "i1":
        put(cv, "bottle", W/2, CY+bob, 1.0*p)
        put(cv, "cross", W/2, CY, 1.0*pop(0.45), 0.95)
    elif key == "i2":
        a = clamp((t-t0-0.3)/1.1)
        for j, (lab, frac, col) in enumerate((("IN", 1-0.42*a, LIME), ("OUT", 1.0, CORAL))):
            y = CY - 90 + j*180
            d.text((W/2-430, y), lab, font=F("anton", 56), fill=GREY, anchor="lm")
            d.rounded_rectangle((W/2-250, y-42, W/2+420, y+42), 26, fill=DARK)
            d.rounded_rectangle((W/2-250, y-42, W/2-250+670*frac*clamp((t-t0)/0.4), y+42), 26, fill=col)
        if a > 0.85:
            d.text((W/2, CY+230), "IN < OUT", font=F("anton", 76), fill=LIME, anchor="mm")
    elif key == "i3":
        put(cv, "incline", W/2, CY+bob*0.5, 1.15*p)
        if t-t0 > 1.6:
            a = clamp((t-t0-1.6)/0.4)
            d.text((W/2, CY+250), "STILL DOING IT IN MONTH 3", font=F("bold", 42),
                   fill=tuple(int(BG[j]+(LIME[j]-BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "i4":
        put(cv, "pbowl", W/2, CY+40+bob, 1.25*p)
        for j, (lab, dx) in enumerate((("BREAKFAST", -330), ("LUNCH", 0), ("DINNER", 330))):
            a = back((t-t0-0.5-j*0.22)/0.35)
            if a <= 0: continue
            d.rounded_rectangle((W/2+dx-140, CY+200, W/2+dx+140, CY+280), 20, fill=DARK)
            d.text((W/2+dx, CY+240), lab, font=F("bold", 32), fill=LIME, anchor="mm")
    elif key == "i5":
        put(cv, "moon", W/2-40, CY-20+bob, 1.0*p)
        for i in range(3):
            a = clamp((t-t0-0.4-i*0.26)/0.3)
            if a > 0:
                d.text((W/2+200+i*64, CY-90-i*74), "Z", font=F("anton", 66+i*26),
                       fill=tuple(int(GREY[j]*a) for j in range(3)), anchor="mm")
        if t-t0 > 1.7:
            d.text((W/2, CY+250), "SHORT SLEEP = HUNGRIER TOMORROW", font=F("bold", 38), fill=GREY, anchor="mm")
    elif key == "i6":
        put(cv, "clock", W/2, CY+bob, 1.0*p)
        a = clamp((t-t0-0.9)/0.4)
        if a > 0:
            d.text((W/2, CY+250), "THE ONE NOBODY WANTS", font=F("bold", 44),
                   fill=tuple(int(BG[j]+(CORAL[j]-BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "oneday":
        cols, rows, s, g = 15, 6, 54, 10
        x0 = W/2 - (cols*s + (cols-1)*g)/2
        y0 = CY - 130
        n = int(90*clamp((t-t0)/1.9))
        for i in range(90):
            x = x0 + (i % cols)*(s+g); y = y0 + (i//cols)*(s+g)
            d.rounded_rectangle((x, y, x+s, y+s), 10,
                                fill=LIME if i < n else DARK)
        d.text((W/2, CY+300), "90 DAYS", font=F("anton", 80), fill=TXT, anchor="mm")
    elif key == "cta":
        a = clamp((t-t0)/0.3); fb = F("black", 140)
        tw = d.textlength("FitEats", font=fb)
        d.text((W/2+6, CY-170+8), "FitEats", font=fb, fill=(0, 0, 0), anchor="mm")
        d.text((W/2, CY-170), "FitEats", font=fb,
               fill=tuple(int(BG[i]+(TXT[i]-BG[i])*a) for i in range(3)), anchor="mm")
        d.ellipse((W/2+tw/2+6, CY-152, W/2+tw/2+38, CY-120), fill=LIME)
        d.text((W/2, CY-70), "30g+ PROTEIN · CALORIES COUNTED · CHENNAI",
               font=F("bold", 30), fill=GREY, anchor="mm")
        put(cv, "pbowl", W/2, CY+110+bob, 1.0*pop(0.2))
        put(cv, "bio", W/2, CY+330, back((t-t0-0.5)/0.4)*(1+0.035*math.sin(t*6)))


def frame(t):
    if t < HOOK_T:
        cv = bg(GLOW["neutral"]).copy(); d = ImageDraw.Draw(cv)
        a = clamp(t/0.14); f = F("anton", 150)
        y = H/2 - 150
        for i, line in enumerate(HOOK):
            col = TXT if i == 0 else LIME
            d.text((W/2+7, y+i*180+8), line, font=f, fill=(0, 0, 0), anchor="mm")
            d.text((W/2, y+i*180), line, font=f,
                   fill=tuple(int(BG[j]+(col[j]-BG[j])*a) for j in range(3)), anchor="mm")
        if t > 0.75:
            b = back((t-0.75)/0.4)
            d.text((W/2, y+430), "6 THINGS", font=F("anton", int(96*b)), fill=GREY, anchor="mm")
        return cv.convert("RGB")

    i = max(j for j, s in enumerate(SC) if s[0] <= t)
    s0, markup, glow, key, cur = SC[i]
    cv = bg(GLOW[glow]).copy(); d = ImageDraw.Draw(cv); cv_ref[0] = cv
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(t/TOTAL), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "REALITY CHECK", font=F("bold", 30), fill=INK, anchor="mm")
    sc = 0.9 + 0.1*back((t-s0)/0.22)
    him = headline_scaled(markup, round(sc, 2))
    cv.alpha_composite(him, (int((W-him.width)/2), int(600-him.height/2+40)))
    draw(cv, d, key, t, s0)
    if cur:
        strip(d, t, cur, revealed6=(t >= 25.71), all_done=(key == "cta"))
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
        sheet.save("contact.jpg", quality=92); print("contact.jpg", n)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "silent.mp4"],
                         stdin=subprocess.PIPE)
    for i in range(int(TOTAL*FPS)):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print("silent.mp4 done")


if __name__ == "__main__":
    main()
