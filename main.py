"""Cron Job Confessions entry, revised after team review.

The excuse has to confess the exact mix-up (monthly versus every
minute) and still sound proud of the one thing that went right:
perfect punctuality. One line, under the 140 character cap.
"""

import os

CONFESSION = (
    'I read "once a month" as "once a minute" - '
    "in my defense, I have never been late since."
)


def main() -> None:
    assert "\n" not in CONFESSION, "confession must stay one line"
    assert len(CONFESSION) <= 140, len(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
