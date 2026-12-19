"""make.fun entry: "The Cold-Email Subject Line Formula".

The subject line leads with the recipient's own problem, not the
sender's pitch: your checkout has no mobile Apple Pay. Then it lowers
the cost of opening to almost nothing -- a teardown already filmed,
47 seconds long -- and ends with a permission check, "send or
delete?", so ignoring it feels like a choice the recipient controls
rather than spam they must dodge. That is why it won both blind
rounds: a busy stranger sees a concrete leak in their own asset, a
quantified tiny artifact proving the sender did the work first, and
an easy exit, all in slots any outreach team can refill for another
recipient, asset or leak.
"""

import os

ENTRY = (
    'Formula: "Your [asset] has [leak], [Name]; I filmed a '
    '[seconds]-second teardown of it — send or delete?" '
    'Example: "Your checkout has no mobile Apple Pay, Priya; '
    'I filmed a 47-second teardown of it — send or delete?"'
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 characters, got {len(ENTRY)}"
    words = len(ENTRY.split())
    assert words < 40, f"entry must be under 40 words, got {words}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
