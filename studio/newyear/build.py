"""FitEats New Year reel - graphics for scenes 2-5 (body VO). Scene 1 is the avatar clip, composited separately.
Times are body-audio relative; the avatar occupies 0 - HOOK_LEN of the finished timeline."""
import math, os, subprocess, sys
sys.path[:0] = [os.path.abspath(p) for p in (".", "../bfast", "../back", "../emo")]
from PIL import Image, ImageDraw
import b2
from b2 import (W, H, FPS, BG, TXT, GREY, DARK, LIME, CORAL, OUT, INK, F, clamp, ease, back,
                sprite, put, SP, bg, GLOW, headline_scaled)
import real2 as R

TOTAL = 24.70          # body audio 24.16 + tail
HOOK_LEN = 5.40        # avatar segment length on the finished timeline
GRAND = HOOK_LEN + TOTAL
CY = 1000
WA = "+91 73391 63082"

SC = [
 (0.00,  "IT'S NOT A [MOTIVATION] PROBLEM", "red",     "clock"),
 (3.20,  "IT'S A [TIME] PROBLEM",           "red",     "notime"),
 (5.94,  "MEET {FITEATS}",                  "lime",    "meals"),
 (12.78, "",                                "lime",    "mantra"),
 (17.46, "MAKE {2027} YOUR HEALTHIEST YEAR","lime",    "year"),
 (19.98, "SUBSCRIBE {TODAY}",               "lime",    "cta"),
]
MANTRA = (("EAT SMART", 12.78), ("STAY FIT", 14.28), ("BE CONSISTENT", 15.60))


def draw(cv, d, key, t, t0):
    p = back((t - t0) / 0.42)
    bob = math.sin(t * 2.2) * 6
    def pop(dt): return back((t - t0 - dt) / 0.38)

    if key == "clock":
        put(cv, "clock", W/2, CY - 40 + bob, 1.15*p)
        a = clamp((t - t0 - 1.5)/0.5)
        if a > 0:
            d.text((W/2, CY + 250), "YOU DON'T LACK DISCIPLINE", font=F("bold", 46),
                   fill=tuple(int(BG[j] + (GREY[j] - BG[j])*a) for j in range(3)), anchor="mm")
    elif key == "notime":
        put(cv, "clock", W/2, CY - 60 + bob, 1.15, a=0.35)
        b = pop(0.0)
        if b > 0:
            pw, ph = 880*b, 170*b
            cy = CY - 40
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), int(44*b), fill=LIME)
            d.text((W/2, cy - 32*b), "NO TIME TO COOK?", font=F("anton", max(10, int(60*b))), fill=INK, anchor="mm")
            d.text((W/2, cy + 40*b), "NO PROBLEM.", font=F("anton", max(10, int(64*b))), fill=INK, anchor="mm")
    elif key == "meals":
        tr = SP.get("tray")
        if tr is not None:
            s = min(1.0, max(0.02, p))
            im = tr.resize((max(2, int(tr.width*s)), max(2, int(tr.height*s))), Image.LANCZOS)
            cv.alpha_composite(im, (int(W/2 - im.width/2), int(CY - 195 - im.height/2 + bob)))
        a0 = clamp((t - t0 - 0.5)/0.4)
        if a0 > 0:
            d.text((W/2, CY + 52), "AN ACTUAL FITEATS TRAY", font=F("bold", 38),
                   fill=tuple(int(BG[j] + (GREY[j] - BG[j])*a0) for j in range(3)), anchor="mm")
        rows = (("HIGH PROTEIN MEALS", 7.40), ("WEIGHT LOSS MEALS", 9.10), ("DAILY DELIVERY", 10.80))
        for i, (lab, tin) in enumerate(rows):
            b = back((t - tin) / 0.38)
            if b <= 0:
                continue
            y = CY + 130 + i*98
            pw, ph = 760*b, 88*b
            d.rounded_rectangle((W/2 - pw/2, y - ph/2, W/2 + pw/2, y + ph/2), int(30*b), fill=LIME)
            d.text((W/2, y), lab, font=F("anton", max(10, int(50*b))), fill=INK, anchor="mm")
    elif key == "mantra":
        for i, (lab, tin) in enumerate(MANTRA):
            b = back((t - tin) / 0.40)
            if b <= 0:
                continue
            y = CY - 190 + i*200
            f = F("anton", max(10, int(112*min(1.0, b))))
            col = LIME if i == 2 else TXT
            d.text((W/2 + 7, y + 8), lab, font=f, fill=(0, 0, 0), anchor="mm")
            d.text((W/2, y), lab, font=f, fill=col, anchor="mm")
            u = clamp((t - tin - 0.25)/0.35)
            if u > 0 and i == 2:
                uw = 620*ease(u)
                d.rounded_rectangle((W/2 - uw/2, y + 86, W/2 + uw/2, y + 98), 6, fill=LIME)
    elif key == "year":
        put(cv, "pbowl", W/2, CY - 20 + bob, 1.15*p)
        b = pop(0.6)
        if b > 0:
            pw, ph = 820*b, 104*b
            cy = CY + 250
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), int(32*b), fill=LIME)
            d.text((W/2, cy), "NOT A PLAN. ACTUAL FOOD.", font=F("anton", max(10, int(52*b))), fill=INK, anchor="mm")
    elif key == "cta":
        b = pop(0.0)
        if b > 0:
            fb = F("black", max(10, int(104*min(1.0, b))))
            tw = d.textlength("FitEats", font=fb)
            d.text((W/2, CY - 230), "FitEats", font=fb, fill=TXT, anchor="mm")
            d.ellipse((W/2 + tw/2 + 8, CY - 214, W/2 + tw/2 + 36, CY - 186), fill=LIME)
        a = clamp((t - t0 - 0.4)/0.4)
        if a > 0:
            d.text((W/2, CY - 130), "YOUR DAILY PARTNER IN HEALTHY EATING", font=F("bold", 38),
                   fill=tuple(int(BG[j] + (GREY[j] - BG[j])*a) for j in range(3)), anchor="mm")
        c = back((t - 21.54) / 0.42)
        if c > 0:
            pw, ph = 880*c, 196*c
            cy = CY + 60
            d.rounded_rectangle((W/2 - pw/2, cy - ph/2, W/2 + pw/2, cy + ph/2), int(46*c), fill=LIME)
            d.text((W/2, cy - 52*c), "DELIVERED IN CHENNAI", font=F("anton", max(10, int(48*c))), fill=INK, anchor="mm")
            d.text((W/2, cy + 20*c), "WHATSAPP", font=F("bold", max(10, int(36*c))), fill=INK, anchor="mm")
            d.text((W/2, cy + 70*c), WA, font=F("black", max(10, int(60*c))), fill=INK, anchor="mm")
        e = clamp((t - 22.6)/0.5)
        if e > 0:
            d.text((W/2, CY + 250), "START YOUR FITNESS JOURNEY TODAY", font=F("bold", 42),
                   fill=tuple(int(BG[j] + (TXT[j] - BG[j])*e) for j in range(3)), anchor="mm")


def frame(t):
    i = max(j for j, s in enumerate(SC) if s[0] <= t)
    s0, markup, glow, key = SC[i]
    cv = bg(GLOW[glow]).copy(); d = ImageDraw.Draw(cv)
    gt = (t + HOOK_LEN) / GRAND
    d.rounded_rectangle((60, 214, W-60, 224), 5, fill=(49, 53, 57))
    d.rounded_rectangle((60, 214, 60+(W-120)*clamp(gt), 224), 5, fill=LIME)
    d.rounded_rectangle((60, 254, 380, 312), 29, fill=LIME)
    d.text((220, 284), "FITEATS 2027", font=F("bold", 30), fill=INK, anchor="mm")
    if markup:
        sc = 0.9 + 0.1*back((t-s0)/0.22)
        him = headline_scaled(markup, round(sc, 2))
        cv.alpha_composite(him, (int((W-him.width)/2), int(490-him.height/2)))
    draw(cv, d, key, t, s0)
    return cv.convert("RGB")


def main():
    b2.build_sprites()
    SP.update(pbowl=R.protein_bowl_real())
    SP.update(tray=Image.open("tray.png").convert("RGBA"))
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
                          "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "graphics.mp4"],
                         stdin=subprocess.PIPE)
    for i in range(int(TOTAL*FPS)):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print("graphics.mp4 done")


if __name__ == "__main__":
    main()
