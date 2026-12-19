# Cache expensive deterministic work

For repeatable transformations, derive a key from the content and everything that can change the result. For document parsing, include the source bytes, parser version, normalization options, output schema and any relevant external model revision. Include the path only when it affects the output.

Example for a small in-memory input with JSON-compatible settings:

```python
import hashlib
import json

def cache_key(data: bytes, parser_version: str, options: dict) -> str:
    record = {
        "input_sha256": hashlib.sha256(data).hexdigest(),
        "parser_version": parser_version,
        "options": options,
        "schema": 1,
    }
    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()
```

Hash large inputs incrementally from the same snapshot the parser will consume. Use stable option types and keys. Partition cached results by authorized scope and recheck access on retrieval. Publish complete entries atomically, validate stored metadata and recompute on corruption. Define expiry and storage limits. Avoid caching when data retention or nondeterminism outweighs the benefit.

Check a rename with identical content, a one-byte change, a parser upgrade and reordered option keys. Only the rename and reordered keys should reuse this example's result.
