#!/usr/bin/env python3
"""Ganti model default bot SENDIRI. Hanya model 9router, hanya profil sendiri.
Pakai: python3 ganti_model.py <model> [--alasan eval|desain-acuan] | --daftar | --sekarang
Tidak menyentuh provider, base_url, atau kunci API."""
import os, re, sys, shutil, time
sys.path.insert(0, os.path.expanduser("~/.hermes/hermes-agent"))
home = os.environ.get("HERMES_HOME", "")
m = re.search(r"/profiles/([^/]+)$", home)
SELF = m.group(1) if m else None
ALLOWED = ["cc/claude-opus-5-5","cx/gpt-6.2-sol","cc/claude-sonnet-5-5","cx/gpt-6.1-terra",
           "cc/claude-haiku-5-5","cx/gpt-6-luna","cx/gpt-6.2-astra"]
PAIR = {"cc/claude-opus-5-5":"cx/gpt-6.2-sol","cx/gpt-6.2-sol":"cc/claude-opus-5-5",
        "cc/claude-sonnet-5-5":"cx/gpt-6.1-terra","cx/gpt-6.1-terra":"cc/claude-sonnet-5-5",
        "cc/claude-haiku-5-5":"cx/gpt-6-luna","cx/gpt-6-luna":"cc/claude-haiku-5-5",
        "cx/gpt-6.2-astra":"cc/claude-opus-5-5"}
TIER = {"cc/claude-opus-5-5":"perencana","cx/gpt-6.2-sol":"perencana","cc/claude-sonnet-5-5":"kerja",
        "cx/gpt-6.1-terra":"kerja","cc/claude-haiku-5-5":"ringan","cx/gpt-6-luna":"ringan","cx/gpt-6.2-astra":"eval/desain-acuan"}
if not SELF: sys.exit("Tolak: HERMES_HOME bukan profil (/opt/data/profiles/<nama>).")
from hermes_cli.config import load_config, save_config
a = sys.argv[1:]
c = load_config(); mod = c["model"]
if "--daftar" in a:
    for k in ALLOWED: print(k, "-", TIER[k], "- cadangan:", PAIR[k])
    sys.exit(0)
if "--sekarang" in a or not a:
    print(SELF, mod.get("default")); sys.exit(0)
new = a[0]
alasan = a[a.index("--alasan")+1] if "--alasan" in a and a.index("--alasan")+1 < len(a) else ""
if new not in ALLOWED: sys.exit("Tolak: model tidak ada di daftar 9router yang diizinkan. Lihat --daftar.")
if mod.get("provider") != "custom" or "20128" not in str(mod.get("base_url")): sys.exit("Tolak: profil ini tidak memakai 9router; jangan diubah.")
if TIER[new] == "perencana" and SELF != "planner": sys.exit("Tolak: Opus dan Sol hanya untuk bot planner.")
if new == "cx/gpt-6.2-astra" and alasan not in ("eval", "desain-acuan"): sys.exit("Tolak: Astra hanya untuk eval atau desain pertama untuk ditiru. Tambah --alasan eval|desain-acuan.")
old = mod.get("default")
shutil.copy(home + "/config.yaml", home + "/config.yaml.before-ganti-model")
mod["default"] = new
fb = c.get("fallback_providers") or [{}]
e = dict(fb[0]); e.update({"provider": "custom", "model": PAIR[new], "base_url": mod["base_url"]})
km = re.match(r"\$\{(\w+)\}", str(mod.get("api_key", "")))
if km: e["key_env"] = km.group(1)
c["fallback_providers"] = [e]
save_config(c)
open("/opt/data/model-changes.log", "a").write("%s %s %s -> %s cadangan=%s alasan=%s\n" % (time.strftime("%F %T"), SELF, old, new, PAIR[new], alasan or "-"))
print("OK %s: %s -> %s (cadangan %s). Berlaku di sesi baru." % (SELF, old, new, PAIR[new]))
