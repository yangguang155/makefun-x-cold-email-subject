# Session note — The Cold-Email Subject Line Formula

- Contest: "The Cold-Email Subject Line Formula"
- Slug: `u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68`
- Repo: `yangguang155/makefun-x-cold-email-subject`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–280 characters; judge criterion 1 caps formula + example at under 40 words total.

## Process

Judge criteria, in order: (1) on-subject formula + filled example under 40
words; (2) practicality — busy stranger opens it, clear at a glance, no
spam gimmicks; (3) specificity — concrete recipient/offer details, real
specifics; (4) reusability — obvious few slots, works for another
recipient/offer/sender; (5) craft — natural compact wording, readable
placeholders, example follows formula exactly. Quality gate v2/v2.1 for a
utility/template contest: non-textbook technique + quantified result +
concrete example + failure check; pure template stacking does not pass.
A full cold-email formula was submitted 2026-12-16 (who-owns/quick-question
angles), so this set used fresh premises: peer proof + observable flaw,
pre-made teardown + delete check, trigger + dated bottleneck, competitor
gap, internal-forward routing, failure-moment diagnostic, cost-of-delay
arithmetic, honest disqualifier.

Eight drafts were blind-judged pairwise against 3 decoys (generic hype,
textbook vague, generic metric claim) by a judge not involved in writing:
the teardown draft won 10/10, 3-0 against the decoys (decoys finished with
0, 1 and 2 wins). A mutation round rewrote the winner five ways (detail,
dialogue, compress, ending, narrator) and blind-judged original + variants
against the decoys: the narrator variant won 8/8, 3-0 against the decoys,
and became the final entry.

Winning text (verbatim, 37 words, 215 characters):

> Formula: "Your [asset] has [leak], [Name]; I filmed a [seconds]-second teardown of it — send or delete?" Example: "Your checkout has no mobile Apple Pay, Priya; I filmed a 47-second teardown of it — send or delete?"

## Why it won

It leads with the recipient's own problem instead of the sender's pitch,
proves the work is already done with a quantified artifact (a filmed
47-second teardown), and ends with a permission/failure check the
recipient controls ("send or delete?"). Four obvious slots — asset, leak,
name, seconds — refill for any recipient or offer, and the example
follows the formula word for word.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-cold-email-subject/` with
four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring
explaining why the formula works, asserts single line, 1–280 characters
and under 40 words, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to
`/output`, UTF-8, no trailing newline, prints the entry), `README.md`
(make.fun badges for this slug and repo, final text, judge criteria,
quality-gate record, run instructions), `LICENSE` (MIT), and this
`SESSION.md`.
