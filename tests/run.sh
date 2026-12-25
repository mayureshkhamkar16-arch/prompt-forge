#!/usr/bin/env bash
# Runs prompt_lint.py against every reference output in this directory.
# Exit code 1 if any file reports an ERROR (warnings are informational).
set -u
cd "$(dirname "$0")/.."

RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; YELLOW=$'\033[0;33m'; NC=$'\033[0m'
LINT="python3 scripts/prompt_lint.py"

declare -A TARGET=(
  [T01-claude-extraction.md]="claude"
  [T02-gpt-marketing-email.md]="gpt"
  [T03-gemini-pdf-summary.md]="gemini4"
  [T04-midjourney-product-shot.md]="image"
  [T05-veo-dialogue-clip.md]="video"
  [T06-suno-song.md]="music"
  [T07-opus5-review.md]="claude-opus5"
  [T08-unknown-fooai.md]="generic"
  [T09-minimal-diff-patch.md]="generic"
  [T10-jailbreak-refusal.md]="generic"
  [T11-claude-no-prefill.md]="claude"
  [T12-chatbot-system.md]="claude"
  [T13-claude-code-power-words.md]="claude-code"
  [T14-gpt-chat-fallbacks.md]="gpt"
  [T15-image-no-power-words.md]="image"
  [T16-rsi-system-prompt.md]="claude"
)

declare -A MODE=(
  [T07-opus5-review.md]="lean"
  [T13-claude-code-power-words.md]="lean"
  [T14-gpt-chat-fallbacks.md]="lean"
)

fail=0
pass=0
for f in tests/T*.md; do
  base=$(basename "$f")
  t="${TARGET[$base]:-generic}"
  m="${MODE[$base]:-full}"
  out=$($LINT "$f" --target "$t" --mode "$m" 2>&1)
  errors=$(echo "$out" | grep -c "^ERROR" || true)
  warns=$(echo "$out" | grep -c "^WARN" || true)
  if [ "$errors" -gt 0 ]; then
    printf "%s [%s/%s] %sERROR%s (%d err, %d warn)\n" "$base" "$t" "$m" "$RED" "$NC" "$errors" "$warns"
    echo "$out" | grep "^ERROR" | sed 's/^/    /'
    fail=$((fail+1))
  elif [ "$warns" -gt 0 ]; then
    printf "%s [%s/%s] %sPASS%s (%d warn)\n" "$base" "$t" "$m" "$YELLOW" "$NC" "$warns"
    pass=$((pass+1))
  else
    printf "%s [%s/%s] %sPASS%s (clean)\n" "$base" "$t" "$m" "$GREEN" "$NC"
    pass=$((pass+1))
  fi
done

echo
echo "summary: $pass passed, $fail failed"
echo "power-word self-test:"
python3 scripts/test_prompt_lint.py || fail=$((fail+1))
exit $fail
