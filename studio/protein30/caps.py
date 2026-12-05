"""Word-grouped caption track for the finished ad, in brand style."""
# (video_start, video_end, text) per spoken segment, mapped onto the assembled timeline
SEGS = [
    (0.00, 3.22, "Did you know your regular lunch has less than 10 grams of protein?"),
    (3.64, 5.00, "You need at least 30 grams."),
    (5.14, 6.47, "And after the age of 30,"),
    (6.66, 9.17, "you lose three to five percent of your muscle every decade."),
    (9.54, 10.90, "Protein is how you slow that down,"),
    (11.08, 13.12, "even if you only want to keep the fitness you already have."),
    (13.30, 18.40, "That's why every FitEats meal is low calorie, high protein, and cooked fresh every day."),
    (18.56, 19.95, "No time to cook a high-protein meal?"),
    (20.16, 22.10, "Order from FitEats. Link in bio."),
]
MAXW = 4   # words per caption card


def ts(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"


lines = []
for a, b, text in SEGS:
    words = text.split()
    chunks = [words[i:i+MAXW] for i in range(0, len(words), MAXW)]
    span = (b - a) / max(1, sum(len(c) for c in chunks))
    t = a
    for c in chunks:
        dur = span * len(c)
        lines.append((t, min(b, t + dur), " ".join(c).upper()))
        t += dur

head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,88,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,7,4,2,80,80,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
body = "".join(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{t}\n" for a, b, t in lines)
open("caps.ass", "w", encoding="utf-8").write(head + body)
print(f"{len(lines)} caption cards")
