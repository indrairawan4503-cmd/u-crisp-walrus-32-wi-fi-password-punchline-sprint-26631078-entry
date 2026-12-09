# PROGRESS — Variant B: Wi-Fi Password Punchline Sprint

Slug: `u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078`
Dir: `~/workspace/makefun/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078-entry-b/`

## Concept
THE GUEST NETWORK EVERYONE GUESSES ON THE FIRST TRY. The guest Wi-Fi password is so obvious that every visitor is online before they even knock — the "security" is a formality nobody respects. One concrete scene (strangers on the sidewalk) + one surprising turn (the router has more friends than its owner). The punchline turns on the password/login itself (judge criterion 1). No meta-pleading, no "funny/lol" labels, no explaining the joke.

## Version history (genuine edits to entry.txt)
- **v1 — 161 chars (OVER LIMIT):** "Our guest Wi-Fi password is 'guest123'. The plumber guessed it, the dog walker guessed it, and the burglar connected from the driveway before he picked the lock." Three-guesser list; too long, burglar turn decent but wordy.
- **v2 — 134 chars:** Cut the dog walker. Same burglar turn, now in range — but the turn was a list payoff, not a snap.
- **v3 — 142 chars (OVER LIMIT):** New turn: "My guest Wi-Fi password is 'password'. Strangers connect from the sidewalk before ringing the doorbell — my router has more friends than I do." Sharper, personal, repeatable — but 2 chars over.
- **v4 — 138 chars:** Trimmed "doorbell" → "bell". In range, same turn.
- **v5 (FINAL) — 130 chars:** "before ringing the bell" → "before knocking". Tightest phrasing; the snap lands in one breath.

## Final joke (exact, 130 chars)
My guest Wi-Fi password is 'password'. Strangers connect from the sidewalk before knocking — my router has more friends than I do.

## Validation (9 Dec 2026, ~10:40 WIB)
- Ran `python3 main.py` twice: `/output/entry.txt` byte-identical both runs; `/output/entry.txt` == repo `entry.txt`.
- Gate: 130 chars, UTF-8, non-whitespace — within 1–140.
- Read-only grader simulation: copied dir to /tmp, chmod a-w, ran main.py → exit code 0, correct 130-char output (root-copy failure swallowed by try/except as designed).
- LICENSE line 1 is exactly `SPDX-License-Identifier: MIT`; `.makefun/owner.json` wallet `FT1ect39XkeTprHy44WyUFprgHZbEUxAvQkWKspfiuPH`; README has the exact 3 linked badges with submission repo name `u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078-entry`.
- No git commands run. No bundling, no submission, no network touched.
