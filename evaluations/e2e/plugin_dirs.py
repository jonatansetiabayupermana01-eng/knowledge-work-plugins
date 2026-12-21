#!/usr/bin/env python3
"""Print the folders to pass to `claude --plugin-dir` for one plugin of this marketplace.

The plugin comes first, then every plugin it lists under "dependencies" in its
plugin.json (and theirs), resolved through .claude-plugin/marketplace.json:
  - a relative source ("./name") is used from this checkout;
  - a "url" or "git-subdir" source is fetched once into CACHE at the pinned "sha".
`--plugin-dir` alone does not install dependencies, so a plugin that declares them
does not load unless they are passed too (Claude Code docs: "Test a plugin and its
dependency locally"). Installing from the marketplace pulls them in by itself.

Usage: plugin_dirs.py ROOT PLUGIN CACHE      (one folder per line)
"""
import json
import subprocess
import sys
from pathlib import Path


def git(*args, cwd):
    subprocess.run(["git", *args], cwd=cwd, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def fetch(root, entry, cache):
    src = entry["source"]
    if isinstance(src, str):
        return (root / src).resolve()
    sha = src.get("sha")
    if not sha:
        sys.exit(f"{entry['name']}: source has no pinned sha")
    dest = cache / f"{entry['name']}-{sha[:12]}"
    if not (dest / ".git").is_dir():
        dest.mkdir(parents=True, exist_ok=True)
        git("init", "-q", cwd=dest)
        git("fetch", "-q", "--depth", "1", src["url"], sha, cwd=dest)
        git("checkout", "-q", "FETCH_HEAD", cwd=dest)
    return dest / src["path"] if src.get("path") else dest


def resolve(root, name, entries, cache, out):
    if name in (p for p, _ in out):
        return
    if name not in entries:
        sys.exit(f"{name}: not in marketplace.json")
    folder = fetch(root, entries[name], cache)
    out.append((name, folder))
    manifest = folder / ".claude-plugin" / "plugin.json"
    deps = json.loads(manifest.read_text()).get("dependencies", []) if manifest.is_file() else []
    for dep in deps:
        resolve(root, dep if isinstance(dep, str) else dep["name"], entries, cache, out)


def main():
    root, plugin, cache = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
    market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text())
    entries = {p["name"]: p for p in market["plugins"]}
    out = []
    resolve(root, plugin, entries, cache, out)
    print("\n".join(str(folder) for _, folder in out))


if __name__ == "__main__":
    main()
