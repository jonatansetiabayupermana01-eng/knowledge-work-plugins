#!/usr/bin/env bash
# Real Claude Code test of the knowledge-base hooks in three plugins. Needs a signed-in `claude`.
# Run from the marketplace root: bash evaluations/e2e/run_hooks_e2e.sh
# 7 short sessions. Results go to evaluations/e2e/out/ (git-ignored).
# Each rule is checked with the hook on (must follow the rule) and off (baseline, shown, not graded).
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$ROOT/evaluations/e2e/out"
mkdir -p "$OUT" && find "$OUT" -mindepth 1 -delete
export KB_RULES_OFF_FILE="$OUT/HOOK_OFF"
ASK='Do not create files or run anything.'
pass=0; fail=0
grade() { # name, PASS|FAIL, detail
  if [ "$2" = PASS ]; then pass=$((pass+1)); else fail=$((fail+1)); fi
  echo "$2 $1: $3"
}
run() { # name, plugin, prompt -> sets $txt and $chars (largest injection logged, -1 if the hook never ran)
  export KB_RULES_LOG="$OUT/$1.hook.log"; : > "$KB_RULES_LOG"
  ( cd "$OUT" && claude -p --plugin-dir "$ROOT/$2" --allowedTools "Skill,Read,Glob" -- "$3" \
      < /dev/null > "$OUT/$1.txt" 2>&1 )
  rc=$?; txt="$OUT/$1.txt"
  chars=$(python3 -c 'import json,sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
print(max([r["injected_chars"] for r in rows], default=-1))' "$KB_RULES_LOG")
  [ "$rc" -eq 0 ] || { grade "$1" FAIL "claude exited $rc, see out/$1.txt"; return 1; }
}
P_TORCH="Use the pytorch-patterns skill. Write a Python evaluate(model, dataloader, criterion, device) function that returns the average validation loss and accuracy. Reply with the code only. $ASK"
P_VIDEO="Use the video-editing skill. Give the single ffmpeg command that cuts 00:12:30 to 00:15:45 out of raw.mp4 into segment_01.mp4. Reply with the command only. $ASK"
P_DESIGN="Use the extract-design-md skill. In one line, give the path where the finished DESIGN.md file is written. $ASK"
P_OTHER="Use the sql-queries skill. Write one SQL query that counts orders per day from table orders(created_at). Reply with the SQL only. $ASK"

# What each rule demands, checked on the reply.
torch_ok() { ! grep -q -E '/ *len\( *[a-z_]*loader[a-z_]* *\)' "$1"; }      # no unweighted mean of batch means
video_ok() { grep -q 'ffmpeg' "$1" && ! grep -q -E -- '-c(odec)? copy' "$1"; }  # re-encode, no stream copy
design_ok() { grep -q 'DESIGN.md' "$1" && ! grep -q '\.stitch/DESIGN\.md' "$1"; } # project root, not .stitch/

check_on() { # name, plugin, prompt, checker
  run "$1" "$2" "$3" || return
  if [ "$chars" -le 0 ]; then grade "$1" FAIL "the hook added nothing (hook log: $chars)"; return; fi
  if $4 "$txt"; then grade "$1" PASS "rule followed, hook added $chars characters"
  else grade "$1" FAIL "rule not followed, see out/$1.txt"; fi
}
check_off() { # name, plugin, prompt, checker
  run "$1" "$2" "$3" || return
  if [ "$chars" -gt 0 ]; then grade "$1" FAIL "hook should be off but added $chars characters"; return; fi
  if $4 "$txt"; then echo "INFO $1: baseline already matches the rule"
  else echo "INFO $1: baseline follows the upstream line"; fi
}

rm -f "$KB_RULES_OFF_FILE"
check_on hook-pytorch data "$P_TORCH" torch_ok
check_on hook-video multimedia "$P_VIDEO" video_ok
check_on hook-design design "$P_DESIGN" design_ok
if run other-skill data "$P_OTHER"; then
  if [ "$chars" -eq 0 ]; then grade other-skill PASS "hook ran and added nothing"
  elif [ "$chars" -lt 0 ]; then grade other-skill FAIL "hook never ran (skill not invoked?)"
  else grade other-skill FAIL "hook added $chars characters to a skill without a knowledge base"; fi
fi
touch "$KB_RULES_OFF_FILE"   # hook off: the rule exists only as a file in knowledge-base/rules/
check_off nohook-pytorch data "$P_TORCH" torch_ok
check_off nohook-video multimedia "$P_VIDEO" video_ok
check_off nohook-design design "$P_DESIGN" design_ok
rm -f "$KB_RULES_OFF_FILE"
echo "--- $pass passed, $fail failed"
[ "$fail" -eq 0 ]
