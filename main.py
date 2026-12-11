"""A Dog's One-Line Yelp Review of Living With You — make.fun bounty entry.

Slug: u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.

One fixed review, written by a dog, about the nightly slipper by the door.
Writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os
import sys

REVIEW = (
    # Four stars, not five: the rating IS the joke — the dog docks a star
    # because the good slipper is never the one left out. The "room service"
    # reframe lands the joke early, in the first clause.
    "★★★★ He leaves a slipper by the door every night, half-eaten, "
    "like room service. Docked one star: the good slipper is never "
    "the one he leaves out."
)

# Sealed gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1-199 characters, not only whitespace. Check the text before writing
# and check the file after writing, so a bad run fails loudly instead
# of silently submitting an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text: str, where: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.exit(f"ERROR: {where} is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        sys.exit(f"ERROR: {where} is only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit(f"ERROR: {where} must be a single line, no newlines")


def main() -> None:
    check_gate(REVIEW, "REVIEW")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    check_gate(written, path)
    if written != REVIEW:
        sys.exit("ERROR: written file differs from REVIEW")
    print(f"wrote {len(REVIEW)} chars ({len(REVIEW.encode('utf-8'))} bytes) to {path}")


if __name__ == "__main__":
    main()
