# Front-tightening pass (revision deck)
A neighbour test showed the card FRONTS (`q`) elicit the headline numbers but not everything on the BACK (`a`): qualifiers ("what it is NOT", which bank key applies), mechanism-linked fixes, and items whose scope the front leaves open. On a revision card the reader must be able to produce the WHOLE back from the front — that is the point of the cluster design ("a miss on any item reopens the card").

For every card in SECTION/final.json (skip `foundation` cards):
1. List every distinct item on the back (numbers, members of lists, fixes, the "not X" lines, DocT-key lines).
2. Rewrite `q` (keep its first instruction line) so EACH back item has a cue in some lettered part: name the variable or question precisely (e.g. "e Intermediate risk: drug, dose, and when to lyse", "g ECPR: who is excluded (4)"), and put the number of members in brackets for every list. A DocT-key line can be cued as "…and the DocT key".
3. Never put the answer in the cue (no numbers or answers on the front).
4. If an item on the back is trivia no question needs and it would bloat the front, you may delete it from `a` instead (record "removed from back: …" in the card-level list you report). Never remove a real-NEET fact or the trap.
5. Keep the same lettering order as the back; if `a` is a list of lettered lines or ifthen/compare rows lettered a, b, c…, the q parts must map 1:1 to them. Set `count` = total items to produce (sum of bracketed counts + single items).
6. Keep each q under ~650 characters; short cue phrases, not sentences.
Also read SECTION/../../neighbour_report.json: for cards listed there, follow its `suggested_q_fix` where sound.
Edit SECTION/final.json in place (only `q`, `count`, and deletions from `a`); validate it parses. Reply with one line per card: new count, and anything removed from a back.
