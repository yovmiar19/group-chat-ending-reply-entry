"""Write the single group-chat-ending reply to entry.txt.

Drafting notes (8+ candidates considered, revised twice):
- Cover-charge / Venmo-per-reply: fresh, but invites payment jokes.
- Next-replier hosts/cooks/drives/pays: strong for plan fights, narrower.
- Screenshot as wedding/performance-review evidence: funny, no stop rule.
- Official ruling / court adjourned: deadpan, but a familiar format.
- Customer-service-voice read-aloud: vivid, people may keep playing.
- Telling Mom who started it: short, but a well-worn threat.
- Dinner penalty for the next reply: relatable, less personal.
- Explain-it-to-your-mother: universal, lived, and makes the next
  message self-incriminating, so the thread actually stops.
Revision 1 added "out loud, starting from the beginning" for stakes.
Revision 2 split those into deadpan fragments for timing and punch.
"""

import os
from pathlib import Path

TEXT = (
    "Whoever types next has to explain this entire argument "
    "to their mother. Out loud. From the beginning."
)


def validate_entry(text: str) -> list[str]:
    """Validate the one-reply entry against the bounty gates.

    Returns the word list so callers can report the count. The reply
    must be a single line (it is one group-chat message), carry no
    leading/trailing whitespace, fit 1-280 characters, and stay at
    or under the 25-word limit.
    """
    words = text.split()
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have edge whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, f"char count out of gate: {len(text)}"
    assert len(words) <= 25, f"word count over limit: {len(words)}"
    return words


def main() -> None:
    words = validate_entry(TEXT)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")

    readback = out_path.read_text(encoding="utf-8")
    assert readback == TEXT, "readback mismatch"
    print(f"wrote {out_path}: {len(words)} words, {len(TEXT)} chars")
    print(readback)


if __name__ == "__main__":
    main()
