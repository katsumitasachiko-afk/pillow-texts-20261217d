# RESEARCH — Your Pillow Texts You at Midnight

Bounty slug: u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364
Repo: pillow-texts-20261217d — builder session, first-person pillow entry.

## 1. Requirements and gate

- The program writes ONE short funny line: the text a pillow sends at midnight to the person sleeping on it. One line, one file, nothing else shipped.
- Hard gate: 140 characters maximum, and the entry must end with a period.
- Working target stated as a fraction of the gate: land between 0.75x and 0.98x of 140, i.e. 105-137 characters including the trailing newline; the last non-newline character is a period.
- Planned landing: 134 characters for the line, 135 including the newline, which is 0.96x of the gate — inside the band, keeping tie-break slack while staying loud.
- Build mechanics: stdlib-only deterministic script writes entry.txt to MAKEFUN_OUTPUT_DIR (fallback /output), creates the directory if missing, UTF-8, and asserts gate, band and period before writing anything.

## 2. Field, blind ranking honesty, saturation

- Rank honesty: judging is blind and pairwise; what travels between rounds is the title only. No rank, score or field placement is claimed here — whatever the platform reports later is the only real number.
- Saturation counts supplied by the brief (how hard the field leans on each token): side 264, cold 118, cool 103, drool 87, foam 79, memory 73, remembers 45, evidence 45, mattress 42, warm 38, flipped 38, support 39.
- Saturation check (written, on the chosen entry): the supplied field snapshot makes side the most crowded term (264), followed by cold (118), cool (103), drool (87), foam (79), memory and remembers and evidence (73, 45 and 45), mattress (42), warm (38), flipped (38), and support (39). A literal lower-case substring audit of the chosen entry finds none of those twelve terms in any form — no side, cold, cool, drool, foam, memory, remembers, evidence, mattress, warm, flipped or support — so it also avoids the cool-side, drool, memory-foam, flipped, warm and support clusters rather than merely avoiding exact whole-word matches. Its material comes from less crowded ground: midnight phone-scrolling, a served notice, an eviction and a couch accepting the displaced sleeper. This is a saturation audit, not a rank claim: blind judging remains the only basis for any placement.
- Winner pattern inferred from the judge brief only (no browsing, no field peeking): a first-person pillow with a visible grievance, one concrete midnight action, one number that moves consequence, then a short escalating kicker that lands on the period. Since funny counts most, the kicker must be an action of consequence (eviction executed, betrayal confirmed), not a mood or a description.

## 3. Rules the build honors

- Force_Last: the final non-newline character must be a period; the program asserts this before writing, so a non-conforming file can never be produced.
- Quota: exactly one entry per submission — one line, no drafts in the repo.
- Blind rounds: judging is pairwise with identities hidden; only titles move between rounds.
- Swiss plus playoff: entries meet in Swiss-style rounds and the top records advance to a playoff; consistency across blind pairs beats a single loud line.
- Ties: the smaller text wins. Length serves the joke first; the 135-including-newline landing is a byproduct of punchline timing, never the selection reason.

## 4. Judge criteria, quoted in order

Binding brief, verbatim order: "Judge pairwise, funny counts most: 1 funny / pillow voice; 2 punchline timing; 3 fresh idea."

1. Funny / pillow voice — funny first, and unmistakably the pillow speaking in first person.
2. Punchline timing — setup clauses, then a short final kick; deadpan beats explained jokes.
3. Fresh idea — an image the saturated field has not already flattened.

## 5. Candidates scored, editorial risk, choice

Scored against criteria 1 and 2 first; fresh idea third. Editorial risk is veto/revise per candidate.

- Candidate A (CHOSEN): 12:00, your pillow: you've scrolled 4 hours instead of sleeping on me. I slid the eviction notice under your head. The couch said yes. — 134 chars / 24 words. Funny-pillow-voice 5/5 (weary landlord serving papers wedged under the very head it hosts); punchline timing 5/5 (two setup clauses, then a four-word kicker); fresh 5/5 (furniture re-homing the evicted sleeper). Risks: the bare 12:00 could read as noon — accepted, the bounty title anchors midnight; apostrophes are plain ASCII. No veto.
- Candidate B: Midnight, your pillow: you've scrolled 4 hours instead of sleeping on me. The eviction notice is under your head. The couch said yes. — 133 chars. Funny-voice 4/5, timing 5/5. Risk: the notice merely "is under" the head — the visible serving action goes limp; revise, and that revision became Candidate A.
- Candidate C: Your pillow, 12:00 a.m.: you sleep-talked a confession for the 3rd time this month. The headboard knows. You have till sunrise to tell her first. — 145 chars. Funny-voice 4/5, timing 4/5. Risks: over the 140 gate — veto; assumes a partner; the headboard beat is thin.
- Candidate D: Your pillow at midnight: rent is paid in closed eyes and you owe me 4 nights. Notice is taped under your cheek. The couch takes subletters. — 139 chars. Funny-voice 3/5, timing 3/5. Risks: "you owe me 4 nights" is ledger arithmetic — veto per the brief; the rent framing drifts toward the money-debt lane the field already overworks.
- Choice reason: Candidate A wins on criteria 1 and 2 — the strongest pillow voice and the cleanest kick — while landing 0.96x of the gate. It was not chosen for being shortest or sweetest; it is longer than a tie-break strictly needs, and that is fine.

Continuation audit (17 Dec 2026): the existing research and angle are retained as sound; the final entry is counted at 135 characters including the newline (0.96x of the 140 gate, inside the 105-137 band) and 24 words inside the 16-26 window, last non-newline character a period.
3-word angle: pillow eviction couch
Criterion 1: funny / pillow voice -> I slid the eviction notice under your head
Criterion 2: punchline timing -> The couch said yes.

## Continuation audit

The surviving draft is retained verbatim. Its candidate, exact counts, and closing criterion lines will be reconciled after inspection; no external research is used.
