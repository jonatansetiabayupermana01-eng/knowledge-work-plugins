"""Read one order per nonblank line and emit JSON with source line numbers."""
from collections import Counter
import json
import re
import sys

ORDER = re.compile(r"Order[ \t]+([0-9]{1,32})[ \t]*\|[ \t]*Rp[ \t]*([0-9]{1,15})")
IDENTIFIER = re.compile(r"Order[ \t]+([0-9]{1,32})(?=[ \t|]|$)")


def extract(lines):
    rows = []
    identifiers = Counter()
    for line_no, text in enumerate(lines, 1):
        text = text.strip()
        if not text:
            continue
        row = {"line": line_no, "id": None, "amount_idr": None, "flags": []}
        match = IDENTIFIER.match(text)
        if match:
            row["id"] = match[1]
            identifiers[match[1]] += 1
        match = ORDER.fullmatch(text)
        if match:
            row["amount_idr"] = int(match[2])
        else:
            row["flags"].append("invalid_amount_or_layout" if row["id"] else "unknown_layout")
        rows.append(row)

    for row in rows:
        if row["id"] and identifiers[row["id"]] > 1:
            row["flags"].append("duplicate_id")
        row["status"] = "review" if row["flags"] else "accepted"
    return rows


if __name__ == "__main__":
    print(json.dumps(extract(sys.stdin), indent=2))
