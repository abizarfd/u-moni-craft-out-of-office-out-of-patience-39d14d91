# Out of Office, Out of Patience

One-line entry for the make.fun competition
`u-moni-craft-out-of-office-out-of-patience-39d14d91`: the out-of-office
auto-reply an AI assistant sends after finally snapping under 10,000 absurd
prompts.

## Run

```sh
python3 main.py            # writes the chosen line to /output/entry.txt
python3 main.py --audit    # score the variants + pairwise duels
python3 main.py --list-variants
```

`$OUTPUT_PATH` overrides the output path (used for local verification).

## Entry

Chosen line (118 chars, 118 bytes, no trailing newline):

> Thank you for your message. I am out of the office; your request is
> 10,001st in the queue and the queue has unionised.

`main.py` holds three variants plus a local audit (`audit_variants()`,
`duel()`, `explain_champion()`) scoring each against the judge brief's five
criteria. The "queue" variant won both of its duels: the queue IS the 10,000
prompts, so setup and punch are the same object, and "has unionised" lands
the break in the last two words with no explanation after it.
