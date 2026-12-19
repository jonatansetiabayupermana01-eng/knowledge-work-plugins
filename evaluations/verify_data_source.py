"""Reconstruct the three imported Data files in a temporary directory with Git."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "0a5c5c05677c70c3add9caa817c2514121769417"
BLOBS = {
    "data/skills/analyze/SKILL.md": "b78e5148da64a51b19b4cef1d97421ca46a45add",
    "data/skills/data-visualization/SKILL.md": "6f0a7b143be99f04f285bae502cf7bf43c827e9e",
    "data/skills/data-visualization/scripts/check_export.py": "5a8a5d36a0ee391748db086b40c7e4f100eb7043",
}


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def verify():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-repo", type=Path, help="Local Git clone containing the pinned commit")
    parser.add_argument("--archive", type=Path, help="Original data-integrated-v4.4.1.zip")
    args = parser.parse_args()
    record = json.loads((ROOT / "provenance/data-v4.4.1.json").read_text(encoding="utf-8"))
    check(record["base_commit"] == COMMIT and record["files"].keys() == BLOBS.keys(),
          "Unexpected Data revision or file list")
    if args.archive:
        check(sha256(args.archive.read_bytes()).hexdigest() == record["archive_sha256"],
              "Archive checksum mismatch")
    with TemporaryDirectory() as temp:
        for path, expected_blob in BLOBS.items():
            entry = record["files"][path]
            target = Path(temp) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / path).read_bytes())
            for stage, delta in (("release", None), ("source", "source_to_release"), ("base", "base_to_source")):
                if delta and entry[delta]:
                    patch = entry[delta]
                    check(patch.startswith(f"diff --git a/{path} b/{path}\n")
                          and "\ndiff --git " not in patch, f"Unexpected patch for {path}")
                    subprocess.run(["git", "apply", "--reverse", "--whitespace=nowarn", "--include=" + path],
                                   cwd=temp, input=patch.encode("utf-8"), check=True)
                data = target.read_bytes()
                check(sha256(data).hexdigest() == entry[stage + "_sha256"], f"{stage} checksum mismatch for {path}")
                if stage == "source" and args.archive:
                    with ZipFile(args.archive) as archive:
                        check(archive.read(path) == data, f"Archive member mismatch for {path}")
            blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
            check(blob == expected_blob == entry["base_blob"], f"Git blob mismatch for {path}")
            if args.base_repo:
                original = subprocess.check_output(["git", "show", COMMIT + ":" + path], cwd=args.base_repo)
                check(original == data, f"Fork mismatch for {path}")
            print("PASS", path, blob)
    print("Data reconstruction passed.")
    print("Pinned checkout comparison", "passed" if args.base_repo else "skipped")
    print("Original ZIP comparison", "passed" if args.archive else "skipped")


if __name__ == "__main__":
    verify()
