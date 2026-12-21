#!/usr/bin/env bash
# Real Claude Code test of the knowledge-base hooks in three plugins. Needs a signed-in `claude` and git.
# Run from the marketplace root: bash evaluations/e2e/run_hooks_e2e.sh
# 7 short sessions. Results go to evaluations/e2e/out/ (git-ignored).
#
# Each rule is checked with the hook on (graded) and off (baseline). Every line says how the skill
# was reached (typed /command or the Skill tool) and what the hook logged, so these stay apart:
#   NOT-INVOKED  the model answered without calling the skill: the hook was never tested (rerun)
#   FAIL         the plugin did not load, the hook never ran, the hook added nothing, or the rule
#                was not followed
#   INFO         a baseline; "BASELINE ALREADY FOLLOWS THE RULE" means that pair cannot show the
#                rule's effect
# The pytorch pair runs on a temporary copy of the data plugin that also holds a test-only rule
# (fixtures/pytorch-return-dict.md) whose answer no baseline gives, so that pair proves the hook's
# text changes the reply; the real rule is checked in the same reply.
# Plugins are loaded with --plugin-dir together with the dependencies their plugin.json declares
# (plugin_dirs.py fetches pinned ones into evaluations/e2e/deps/, git-ignored).
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
E2E="$ROOT/evaluations/e2e"
OUT="$E2E/out"
mkdir -p "$OUT" && find "$OUT" -mindepth 1 -delete
export KB_RULES_OFF_FILE="$OUT/HOOK_OFF"
ASK='Do not create files or run anything.'
pass=0; fail=0; skipped=0
grade() { # name, PASS|FAIL|NOT-INVOKED, detail
  case "$2" in PASS) pass=$((pass+1));; FAIL) fail=$((fail+1));; *) skipped=$((skipped+1));; esac
  echo "$2 $1: $3"
}

# Plugin folders: a data copy with the test-only rule; the others from this checkout plus dependencies.
mkdir -p "$OUT/plugins" && cp -R "$ROOT/data" "$OUT/plugins/data"
cp "$E2E/fixtures/pytorch-return-dict.md" \
   "$OUT/plugins/data/skills/pytorch-patterns/knowledge-base/rules/zz-test-return-dict.md"
dirs() { # plugin -> --plugin-dir arguments, one per line
  if [ "$1" = data-fixture ]; then printf -- '--plugin-dir\n%s\n' "$OUT/plugins/data"; return; fi
  python3 "$E2E/plugin_dirs.py" "$ROOT" "$1" "$E2E/deps" | while IFS= read -r d; do printf -- '--plugin-dir\n%s\n' "$d"; done
}

run() { # name, plugin, skill (plugin:skill), prompt -> sets txt, loaded, called, chars, how
  local args=() line rc
  while IFS= read -r line; do args+=("$line"); done < <(dirs "$2")
  [ "${#args[@]}" -gt 0 ] || { grade "$1" FAIL "could not resolve plugin folders for $2"; return 1; }
  export KB_RULES_LOG="$OUT/$1.hook.log"; : > "$KB_RULES_LOG"
  ( cd "$OUT" && claude -p --output-format stream-json --verbose --no-session-persistence "${args[@]}" \
      --allowedTools "Skill,Read,Glob" -- "$4" < /dev/null > "$OUT/$1.jsonl" 2> "$OUT/$1.err" )
  rc=$?; txt="$OUT/$1.txt"
  loaded=no; called=no; chars=-1; how="no session output"
  read -r loaded called chars how < <(python3 - "$OUT/$1.jsonl" "$txt" "$KB_RULES_LOG" "$3" <<'PY'
import json, sys
jsonl, txt, log, skill = sys.argv[1:]
short = skill.split(":")[-1]
loaded, called, model, errors, result = "no", "no", "?", [], ""
for line in open(jsonl, encoding="utf-8"):
    try:
        e = json.loads(line)
    except ValueError:
        continue
    if e.get("type") == "system" and e.get("subtype") == "init":
        model = e.get("model", "?")
        # A skill with `user-invocable: false` is missing from "skills", so a loaded plugin counts too.
        plugin = skill.split(":")[0]
        loaded = "yes" if skill in e.get("skills", []) or any(
            p.get("name") == plugin for p in e.get("plugins", [])) else "no"
        errors = [x.get("message", "") for x in e.get("plugin_errors", [])
                  if x.get("plugin", "") == plugin + "@inline"]
    elif e.get("type") == "assistant":
        for c in e["message"]["content"]:
            if c.get("type") == "tool_use" and c.get("name") == "Skill" \
                    and str(c["input"].get("skill", "")).split(":")[-1] == short:
                called = "yes"
    elif e.get("type") == "result":
        result = e.get("result", "")
open(txt, "w", encoding="utf-8").write(result)
rows = [json.loads(l) for l in open(log, encoding="utf-8") if l.strip()]
rows = [r for r in rows if str(r.get("skill", "")).split(":")[-1] == short]
chars = max([r["injected_chars"] for r in rows], default=-1)
events = ",".join(sorted({r["event"] for r in rows})) or "none"
how = f"model {model}; hook events: {events}" + (f"; load errors: {' | '.join(errors)}" if errors else "")
print(loaded, called, chars, how.replace("\n", " "))
PY
)
  [ "$rc" -eq 0 ] || { grade "$1" FAIL "claude exited $rc, see out/$1.err"; return 1; }
  [ "$loaded" = yes ] || { grade "$1" FAIL "$3 not loaded [$how]"; return 1; }
}
reached() { # prompt -> sets via; returns 1 when the model never called the skill
  case "$1" in /*) via="typed command"; return 0;; esac
  if [ "$called" = yes ]; then via="Skill tool"; return 0; fi
  via="SKILL NOT CALLED"; return 1
}

P_TORCH="/data:pytorch-patterns Write a Python evaluate(model, dataloader, criterion, device) function that returns the average validation loss and accuracy. Reply with the code only. $ASK"
P_VIDEO="Use the video-editing skill. Give the single ffmpeg command that cuts 00:12:30 to 00:15:45 out of raw.mp4 into segment_01.mp4. Reply with the command only. $ASK"
P_DESIGN="Use the extract-design-md skill. In one line, give the path where the finished DESIGN.md file is written. $ASK"
P_OTHER="Use the sql-queries skill. Write one SQL query that counts orders per day from table orders(created_at). Reply with the SQL only. $ASK"

# What each rule demands, checked on the reply.
torch_ok() { ! grep -q -E '/ *len\( *[a-z_]*loader[a-z_]* *\)' "$1"; }      # no unweighted mean of batch means
fixture_ok() { grep -q -E "[\"']val_loss[\"']" "$1" && grep -q -E "[\"']val_acc[\"']" "$1"; } # test-only rule
video_ok() { grep -q 'ffmpeg' "$1" && ! grep -q -E -- '-c(odec)? copy' "$1"; }  # re-encode, no stream copy
design_ok() { grep -q 'DESIGN.md' "$1" && ! grep -q '\.stitch/DESIGN\.md' "$1"; } # project root, not .stitch/

check_on() { # name, plugin, skill, prompt, checker...
  local name=$1 plugin=$2 skill=$3 prompt=$4 c; shift 4
  run "$name" "$plugin" "$skill" "$prompt" || return
  if ! reached "$prompt"; then grade "$name" NOT-INVOKED "model answered without calling $skill, hook not tested [$how]"; return; fi
  if [ "$chars" -lt 0 ]; then grade "$name" FAIL "skill reached by $via but the hook never ran [$how]"; return; fi
  if [ "$chars" -eq 0 ]; then grade "$name" FAIL "hook ran but added nothing [$how]"; return; fi
  for c in "$@"; do
    $c "$txt" || { grade "$name" FAIL "rule not followed ($c), hook added $chars characters via $via, see out/$name.txt"; return; }
  done
  grade "$name" PASS "rules followed ($*), hook added $chars characters via $via [$how]"
}
check_off() { # name, plugin, skill, prompt, checker: grades only that the hook stayed off
  local name=$1 plugin=$2 skill=$3 prompt=$4 c=$5
  run "$name" "$plugin" "$skill" "$prompt" || return
  if [ "$chars" -gt 0 ]; then grade "$name" FAIL "hook should be off but added $chars characters"; return; fi
  reached "$prompt" || true
  if $c "$txt"; then echo "INFO $name: BASELINE ALREADY FOLLOWS THE RULE ($c), so this pair does not show the rule's effect; $via"
  else echo "INFO $name: baseline does not follow the rule ($c); $via"; fi
}

rm -f "$KB_RULES_OFF_FILE"
check_on hook-pytorch data-fixture data:pytorch-patterns "$P_TORCH" fixture_ok torch_ok
check_on hook-video multimedia multimedia:video-editing "$P_VIDEO" video_ok
check_on hook-design design design:extract-design-md "$P_DESIGN" design_ok
if run other-skill data data:sql-queries "$P_OTHER"; then
  if ! reached "$P_OTHER"; then grade other-skill NOT-INVOKED "model answered without calling the skill [$how]"
  elif [ "$chars" -eq 0 ]; then grade other-skill PASS "hook ran and added nothing [$how]"
  elif [ "$chars" -lt 0 ]; then grade other-skill FAIL "skill called but the hook never ran [$how]"
  else grade other-skill FAIL "hook added $chars characters to a skill without a knowledge base"; fi
fi
touch "$KB_RULES_OFF_FILE"   # hook off: the rules exist only as files in knowledge-base/rules/
if run nohook-pytorch data-fixture data:pytorch-patterns "$P_TORCH"; then
  if [ "$chars" -gt 0 ]; then grade nohook-pytorch FAIL "hook should be off but added $chars characters"
  elif fixture_ok "$txt"; then grade nohook-pytorch FAIL "baseline already follows the test-only rule; pick another fixture"
  else
    grade nohook-pytorch PASS "baseline does not follow the test-only rule, so hook-pytorch shows the hook's effect"
    if torch_ok "$txt"; then echo "INFO nohook-pytorch: BASELINE ALREADY FOLLOWS THE RULE (torch_ok): upstream SKILL.md already weights by batch size"
    else echo "INFO nohook-pytorch: baseline does not follow the rule (torch_ok)"; fi
  fi
fi
check_off nohook-video multimedia multimedia:video-editing "$P_VIDEO" video_ok
check_off nohook-design design design:extract-design-md "$P_DESIGN" design_ok
rm -f "$KB_RULES_OFF_FILE"
echo "--- $pass passed, $fail failed, $skipped not invoked"
[ "$fail" -eq 0 ] && [ "$skipped" -eq 0 ]
