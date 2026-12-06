# Held 6 Dec 2026 — Mixkit Restricted Licence clips

Both Monday 7 Dec Reels were pulled from the queue before publishing because
they contain Mixkit clips carrying the **Stock Video Restricted License**
("personal use only"), not the Free Licence. FitEats is a commercial account,
so these clips cannot be used.

Restricted clips found, by Reel:

- 2026-12-07_1900_newyear-fiteats: 48610 (office worker asleep),
  35805 (person preparing a salad), 21529 (mixing a fresh salad)
- 2026-12-07_2100_transform: 24849 (woman on bathroom scales),
  17202 (boiling white eggs), 24063 (exhausted worker late at night)

Cause: Mixkit category pages do not show which licence a clip carries, and the
per-clip check was only run on some Reels. Restricted pages say "under the
Mixkit Restricted License" without the words "Stock Video", so an earlier
pattern match reported them as unknown rather than restricted.

Fix going forward: verify EVERY clip individually before it enters a build,
matching /under the Mixkit (Stock Video )?(Free|Restricted) Licen[cs]e/.
