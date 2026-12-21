# Local order parser example

Read when extracting order or invoice lines with rupiah amounts.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Flag an ambiguous rupiah amount

**Type:** example

**Rule:** [extract_orders.py](../../scripts/extract_orders.py) reads one order per nonblank line with a unique numeric ID and an ungrouped whole-rupiah amount, from standard input, and prints JSON without network calls. Run it from the skill folder with Python 3.10+.

```sh
printf '%s\n' 'Order 001 | Rp 2500000' 'Order 002 | Rp 2,5' | python3 scripts/extract_orders.py
```

The first line keeps ID `001` and amount `2500000`; the second is flagged for review because its amount format is ambiguous. Adapt the schema and checks before using another layout.

**Reason:** The upstream examples parse quiz items; this shows leading zeros and locale ambiguity on order lines.

**Trigger case:** none yet.

**Evidence:** none yet.
