# Stock clip manifest

Every Mixkit clip used in a published or queued Reel, with its clip ID and
verified licence. **Record a clip here the moment it is downloaded** — the
6 Dec 2026 Restricted-licence incident happened because local filenames
(`overtime.mp4`, `scales.mp4`) were never tied back to a Mixkit ID, so the
licence could not be re-checked later.

## How to verify a licence (the only reliable method)

Fetch `https://mixkit.co/free-stock-video/x-<ID>/` (Mixkit resolves by the
trailing ID, the slug is ignored) and match the raw HTML against:

    /Mixkit [A-Za-z ]{0,20}Licen[cs]e/

- `Mixkit Stock Video Free License` → usable commercially
- `Mixkit Restricted License` → **personal use only, unusable for FitEats**

**Do not trust the JSON-LD `"license"` field.** It reports
`https://mixkit.co/license/#videoFree` on *every* clip page, including clips
that are Restricted. Verified 6 Dec 2026 against 17202, 24849 and 36076.

Mixkit's own search (`/search/?s=`) returns 404 — browse the category pages
(`/free-stock-video/<category>/?page=N`) instead.

To identify an existing local file whose ID was never recorded: import the
candidate clip and compare `md5sum` with the local file. Mixkit serves
byte-identical files, so a match is proof (this is how `overtime.mp4` was
confirmed as 39854).

## RESTRICTED — never use

| ID | Title |
|----|-------|
| 13169 | Scrolling through food pictures |
| 17202 | Boiling white eggs |
| 21529 | Mixing a fresh salad with oil |
| 24055 | Tired man asleep at desk |
| 24063 | Exhausted worker having a break late at night |
| 24849 | Woman on bathroom scales |
| 35805 | Person preparing a salad in a bowl |
| 36076 | Unhappy woman in mirror |
| 48610 | Office worker falling asleep at their desk |
| 49231 | Vegetables into the pan in slow motion |

## FREE — verified individually

| ID | Title | Local name |
|----|-------|-----------|
| 3816 | Rice grains in detail | rice |
| 4500 | Upset woman sitting on the floor | upset |
| 4511 | Sad girl looking out the window | sadwindow |
| 4573 | Adult woman looking in the mirror | — |
| 4857 | Couple having breakfast cereal and see their cell phones | cerealphone |
| 4866 | Breakfast at a table with bread, coffee and fruit | bfasttable |
| 4872 | Two coworkers talking and laughing | coworkers |
| 26091 | Man eats watching television on a rainy night | tvdinner |
| 26094 | Cutting a sandwich in half for a healthy lunch | — |
| 39789 | Girl lying down chatting on her cell phone before sleeping | bedphone |
| 39838 | Man working in an office at night | — |
| 39854 | Exhausted man working in an office overtime | overtime |
| 40524 | Top view of a woman slicing vegetables | slicing2 |
| 40531 | Healthy salad | healthysalad |
| 41350 | Woman eating noodles | noodles |
| 42733 | Woman getting ready in front of a mirror | wready |
| 42906 | Beating the eggs for breakfast | — |
| 42909 | Woman serving eggs in a pan for breakfast | breakfast |
| 42910 | Woman flipping her egg omelet | — |
| 43011 | Cracking eggs in a bowl | crackeggs |
| 43922 | Preparing a slice of bread with avocado and vegetables | breadprep |
| 43925 | Preparing a bowl with yogurt and fruit | — |
| 44001 | Close up shot of a pepperoni pizza | — |
| 44431 | Woman training, back to camera | wdumbbell |
| 50133 | Young man in a hoodie studying at night | — |
| 51399 | Restless woman with insomnia trying to sleep | noenergy |
| 52111 | Young woman in a snug outfit doing squats with dumbbells | — |
| 52457 | Fresh tomato slices falling into a bowl of lettuce | tomatobowl |
| 100522 | Woman on a strength training machine | — |
| 100523 | Woman using a gym machine for strength training | strength |
| 101452 / 101455 / 101534 / 101540 / 101541 / 101542 | Indian woman at desk — office shoot | p_desk, p_focus, p_hands, p_notes, p_couch |

## Still unverified

These sit in already-published Reels and were never tied to an ID. Identify
them by md5 against candidate clips before reusing them anywhere:
`fireworks`, `doorstep`, `silhouette`, `barbell`, `tracklegs`, `ropes`,
`shoelaces`, `stopwatch`, `trailrun`, `alarmdark`, `alarmwake`, `slicing`,
`celebrate`, `street`, `frustrated`, `biz1`, `biz2`, `bottom`, `nuggets`.
