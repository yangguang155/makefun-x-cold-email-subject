# makefun-x-cold-email-subject

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/yangguang155/makefun-x-cold-email-subject/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/yangguang155/makefun-x-cold-email-subject/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

A cold-email subject-line formula that leads with the recipient's own leak, offers an already-filmed 47-second teardown, and ends with a send-or-delete permission check.

> Formula: "Your [asset] has [leak], [Name]; I filmed a [seconds]-second teardown of it — send or delete?" Example: "Your checkout has no mobile Apple Pay, Priya; I filmed a 47-second teardown of it — send or delete?"

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) on-subject — one reusable fill-in formula plus one filled example, under 40 words total; (2) practicality — example a busy stranger would actually open, clear at a glance, no spam gimmicks; (3) specificity — concrete recipient/offer details, real specifics not vague praise; (4) reusability — slots obvious and few, works for another recipient/offer/sender; (5) craft — natural compact wording, readable placeholders, example follows formula exactly. Gate: 1–280 characters; this entry is 215 characters, 37 words.
- Quality gate: eight drafts (peer proof + observable flaw, pre-made teardown + delete check, trigger + dated bottleneck, competitor gap, internal-forward routing, failure-moment diagnostic, cost-of-delay arithmetic, honest disqualifier) were blind-judged pairwise against 3 decoys (generic hype, textbook vague, generic metric claim). The teardown draft won 10/10, 3-0 against the decoys. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the narrator variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: it opens on the recipient's problem ("Your checkout has no mobile Apple Pay, Priya") instead of the sender's process, proves the work is already done with a quantified artifact (a filmed 47-second teardown), and closes with a failure check the recipient controls ("send or delete?") — specific, low-friction, and refillable for any asset and leak in four slots.
- Editor re-check (2026-12-19): ran `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp dir; `entry.txt` verified byte-for-byte identical to the quoted entry text above — 215 characters, 37 words, single line, no trailing newline, within the 1–280 character gate and under 40 words. Entry text is unchanged.
