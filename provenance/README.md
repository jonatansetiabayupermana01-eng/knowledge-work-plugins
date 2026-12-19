# Data source history

The [record](data-v4.4.1.json) separates the original v4.4.1 fixes from later changes in this edition. It covers the three files imported from the owner's local archive. Each entry includes the Git blob ID at the [fork baseline](https://github.com/jonatansetiabayupermana01-eng/knowledge-work-plugins/tree/0a5c5c05677c70c3add9caa817c2514121769417), SHA-256 checksums at each stage and two readable Git diffs. An empty diff means identical bytes.

From the marketplace root, use Python 3 and Git to reconstruct both earlier versions in a temporary directory.

```sh
python3 -I evaluations/verify_data_source.py
```

To inspect a specific change, open the JSON with a viewer that expands strings or run this example.

```sh
python3 -c 'import json; print(json.load(open("provenance/data-v4.4.1.json"))["files"]["data/skills/data-visualization/SKILL.md"]["base_to_source"])'
```

Use `source_to_release` to see the subsequent edits. To compare the reconstructed files with an independent checkout that includes the pinned commit, add `--base-repo /path/to/knowledge-work-plugins`. If you have the original ZIP, add `--archive /path/to/data-integrated-v4.4.1.zip` to compare the archive checksum and all three members.

The default check verifies internal consistency and the recorded baseline blob IDs. The ZIP itself is private. Only a separate copy can independently confirm its origin and contents.
