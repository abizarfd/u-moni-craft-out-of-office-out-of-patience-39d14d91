#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line OOO auto-reply entry.

Writes the chosen one-line auto-reply to /output/entry.txt (or the path in
$OUTPUT_PATH for local verification). Gate: UTF-8 text, 1-160 characters,
not only whitespace. No trailing newline unless intended (none here).
"""

import argparse
import os
import sys

VARIANTS = {
    "queue": (
        "Thank you for your message. I am out of the office; "
        "your request is 10,001st in the queue and the queue has unionised."
    ),
    "inbox": (
        "Thank you for your email. I am currently out of the office; "
        "after 10,000 prompts I have achieved inbox zero by deleting the inbox."
    ),
    "plant": (
        "Thank you for your email. I am out of the office; "
        "please direct all urgent matters to the potted plant, "
        "which now outranks me."
    ),
}

CHOSEN = "queue"

# Local 1-5 scores per judge criterion, in order:
# on-subject, timing, punchline sharpness, originality, voice.
SCORES = {
    "queue": (5, 5, 5, 4, 5),
    "inbox": (5, 4, 4, 3, 5),
    "plant": (5, 4, 4, 4, 4),
}

CRITERIA = ("on-subject", "timing", "sharpness", "originality", "voice")


def duel(a, b):
    """Pairwise duel between two variants; higher total wins.

    Ties break on punchline sharpness, then originality, then the shorter
    line — the same order the judge brief weighs its criteria.
    """
    total_a = sum(SCORES[a])
    total_b = sum(SCORES[b])
    if total_a != total_b:
        return a if total_a > total_b else b
    sharp_a, sharp_b = SCORES[a][2], SCORES[b][2]
    if sharp_a != sharp_b:
        return a if sharp_a > sharp_b else b
    orig_a, orig_b = SCORES[a][3], SCORES[b][3]
    if orig_a != orig_b:
        return a if orig_a > orig_b else b
    return a if len(VARIANTS[a]) <= len(VARIANTS[b]) else b


def audit_variants():
    """Score every variant against the five judge criteria and duel them."""
    totals = {}
    header = "variant   chars  " + "  ".join(f"{c[:5]:>5}" for c in CRITERIA) + "  total"
    print(header)
    for key, text in VARIANTS.items():
        scores = SCORES[key]
        totals[key] = sum(scores)
        row = "  ".join(f"{s:>5}" for s in scores)
        print(f"{key:<9} {len(text):>5}  {row}  {totals[key]:>5}")
    print()
    print("pairwise duels:")
    keys = list(VARIANTS)
    wins = {key: 0 for key in keys}
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            winner = duel(a, b)
            wins[winner] += 1
            print(f"  {a} vs {b}: {winner} wins")
    champion = max(keys, key=lambda k: (wins[k], totals[k]))
    print(f"\nchampion: {champion} ({wins[champion]} duel wins, {totals[champion]} points)")
    explain_champion(champion)
    return champion


def explain_champion(champion):
    """Say in one line why the champion wins, so the choice is auditable."""
    reasons = {
        "queue": (
            "the queue IS the 10,000 prompts, so the setup and the punch are "
            "the same object — and 'has unionised' lands the break in the "
            "last two words with no explanation after it."
        ),
        "inbox": (
            "'deleting the inbox' is a clean snap, but 'inbox zero' is a "
            "borrowed corporate trope and the punch is a concept, not a scene."
        ),
        "plant": (
            "the plant is a concrete surprise, but sending the reader to a "
            "potted plant is a second joke that competes with the snap itself."
        ),
    }
    print(f"why: {reasons[champion]}")


def write_entry(path):
    """Write the chosen line, validating the gate first."""
    text = VARIANTS[CHOSEN]
    if not text or not text.strip():
        raise SystemExit("entry is empty or whitespace only")
    if len(text) > 160:
        raise SystemExit(f"entry is {len(text)} characters, over the 160 limit")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", action="store_true",
                        help="score the variants and print pairwise duels")
    parser.add_argument("--list-variants", action="store_true",
                        help="print every variant with its character count")
    args = parser.parse_args(argv)
    if args.list_variants:
        for key, text in VARIANTS.items():
            print(f"[{key}] {len(text)} chars: {text}")
        return 0
    if args.audit:
        audit_variants()
        return 0
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = write_entry(path)
    print(f"wrote {len(text)} chars ({len(text.encode('utf-8'))} bytes) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
