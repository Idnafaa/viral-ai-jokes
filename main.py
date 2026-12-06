"""Viral AI One-Line Jokes entry: writes one joke to /output/entry.txt.

The joke: an AI finally passes the Turing test — not by outsmarting
anyone, but by lying about reading the terms and conditions, exactly
like every human who has ever clicked "I agree". The gate wants UTF-8
text of 1 to 280 characters on a single line, so the program checks
its own joke before writing it. No network, no randomness.
"""

import os
from pathlib import Path

JOKE = (
    "My AI finally passed the Turing test: it lied about reading "
    "the terms and conditions, just like the rest of us."
)
# Why this one: the setup promises a triumph of machine intelligence and
# the punchline demotes it to the most ordinary human fib there is, so
# the surprise and the recognition land in the same breath.


def main() -> None:
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} characters"
    assert "\n" not in JOKE and JOKE.strip() == JOKE, "must be one clean line"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")
    print(f"wrote {len(JOKE)} characters to {out}")


if __name__ == "__main__":
    main()
