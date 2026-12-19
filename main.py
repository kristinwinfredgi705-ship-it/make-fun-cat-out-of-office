"""Write the cat's one-line out-of-office auto-reply to entry.txt.

The bounty asks for one short, funny line: the out-of-office email
auto-reply a cat sets up while its owner is away on vacation.

Revision notes: the first draft leaned on the stock beats of a cat
promoting itself to management and knocking mail off a desk. This
version keeps the deadpan auto-reply register but gives the cat an
inbox-triage policy only a cat would write -- urgent mail is sat on
(the way a cat sits on the one important paper in the room), tuna
jumps the queue, and the service-level promise is measured in
business naps. Three feline priorities, one clean payoff at the end.
"""

import os
from pathlib import Path

# The reply is assembled from its three beats so each one stays
# visible and editable on its own: who is writing and why, how the
# inbox is triaged, and the response-time promise that lands last.
OPENING = "Auto-reply from the cat: my human is on vacation, so I run this inbox now"
TRIAGE = "urgent mail gets sat on, tuna jumps the queue"
PROMISE = "all replies take 3–5 business naps"

REPLY = f"{OPENING} — {TRIAGE}, and {PROMISE}."


def check(reply: str) -> None:
    """Fail loudly if the reply ever drifts outside the bounty spec."""
    if not 1 <= len(reply) <= 200:
        raise ValueError(f"reply is {len(reply)} characters, spec is 1-200")
    if "\n" in reply or "\r" in reply:
        raise ValueError("reply must be a single line")
    if not reply.strip():
        raise ValueError("reply must not be only white space")
    # The judge's first criterion is staying on subject, so guard the
    # two facts the line must never lose: a cat is writing, and its
    # human is away on vacation.
    lowered = reply.lower()
    for required in ("cat", "vacation"):
        if required not in lowered:
            raise ValueError(f"reply must mention {required!r} to stay on subject")


def main() -> None:
    check(REPLY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
