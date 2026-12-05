"""Caption track from the Scribe word timings of both takes (hook at 0, body at HOOK_LEN)."""
import json
MAXW, GAP, HOOK_LEN = 4, 0.42, 5.40

def load(path, offset):
    d = json.load(open(path))
    return [{"text": w["text"], "start": w["start"] + offset, "end": w["end"] + offset}
            for w in d["words"] if w.get("type") == "word"]

words = load("wt_hook.json", 0.0) + load("wt.json", HOOK_LEN)

sents, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    if w["text"].rstrip().endswith((".", "?", "!")) or nxt is None or (nxt["start"] - w["end"]) >= GAP:
        sents.append(cur); cur = []

cards = []
for sent in sents:
    n = len(sent); k = max(1, -(-n // MAXW)); base, extra = divmod(n, k); i = 0
    for j in range(k):
        size = base + (1 if j < extra else 0)
        cards.append(sent[i:i + size]); i += size

def ts(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"

lines = []
for k, c in enumerate(cards):
    a, b = c[0]["start"], c[-1]["end"]
    nxt = cards[k + 1][0]["start"] if k + 1 < len(cards) else b + 0.5
    b = min(nxt - 0.03, b + 0.30)
    txt = " ".join(x["text"] for x in c).upper().replace(",", "")
    txt = txt.replace("TWENTY TWENTY-SEVEN", "2027")
    lines.append((a, b, txt))

head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,84,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,7,4,2,80,80,400,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open("caps.ass", "w", encoding="utf-8").write(
    head + "".join(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{t}\n" for a, b, t in lines))
print(f"{len(lines)} cards")
for a, b, t in lines: print(f"  {a:5.2f}-{b:5.2f}  {t}")
