# Parse order lines locally

The [sample parser](../scripts/extract_orders.py) accepts one order per nonblank line with a unique numeric ID and an ungrouped whole-rupiah amount. Run from the skill directory with Python 3.10+.

```sh
printf '%s\n' 'Order 001 | Rp 2500000' 'Order 002 | Rp 2,5' | python3 scripts/extract_orders.py
```

The first line keeps ID `001` and amount `2500000`. The second is flagged for review because its amount format is ambiguous. The example reads standard input, emits JSON and makes no network calls. Adapt the schema and validation rules before using a different layout.
