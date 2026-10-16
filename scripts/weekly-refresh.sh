#!/usr/bin/env bash
#
# weekly-refresh.sh — reconcile product-os boards against all repos, once per week.
#
# Resilience model (matches Sheldon's ask "Friday, else Sunday, else Monday, until it runs"):
#   * A systemd USER timer fires this on Fri, Sun, Mon at 09:00, with Persistent=true so a
#     run missed because the laptop was OFF is caught up at next boot.
#   * A once-per-ISO-week guard means the FIRST successful run each week stamps the week and
#     every later fire that week is a no-op. If a run FAILS, the week is NOT stamped, so the
#     next fallback day retries — "until it runs."
#   * On failure it writes REFRESH-STATUS.md (FAILED) + logs + tries a desktop notification,
#     and exits non-zero so systemd's OnFailure unit also fires.
#
set -uo pipefail

# ---- paths ------------------------------------------------------------------
PROJECT_DIR="/home/sheldongomes/AIProjects/product-os"
PROJECTS_ROOT="/home/sheldongomes/AIProjects"
CLAUDE_BIN="/home/sheldongomes/.local/bin/claude"
REPORT_DIR="$PROJECT_DIR/reports/refresh"
LOG_FILE="$REPORT_DIR/refresh.log"
STAMP_FILE="$REPORT_DIR/.last-success-week"
STATE_FILE="$REPORT_DIR/.state"                 # holds consecutive-failure count
STATUS_FILE="$PROJECT_DIR/REFRESH-STATUS.md"
PROMPT_TEMPLATE="$PROJECT_DIR/.claude/refresh-prompt.md"
FACTS_FILE="$REPORT_DIR/.raw-facts-latest.md"

# Repos to scan (product repos only; product-os itself is the target).
REPOS=(redink/qqq-anomaly-lab-repo redink/scoring-pipeline redink/redink-ui redink/qqq-eval-suite linkedin-coach)

DATE="$(date +%Y-%m-%d)"
ISO_WEEK="$(date +%G-W%V)"
NOW="$(date '+%Y-%m-%d %H:%M:%S %Z')"

export PATH="/home/sheldongomes/.local/bin:/usr/local/bin:/usr/bin:/bin"
export HOME="/home/sheldongomes"

mkdir -p "$REPORT_DIR"
log() { echo "[$NOW] $*" >> "$LOG_FILE"; }

# ---- 0. once-per-week guard -------------------------------------------------
FORCE=0
[[ "${1:-}" == "--force" ]] && FORCE=1
if [[ "$FORCE" -eq 0 && -f "$STAMP_FILE" && "$(cat "$STAMP_FILE" 2>/dev/null)" == "$ISO_WEEK" ]]; then
  log "SKIP: $ISO_WEEK already refreshed successfully."
  exit 0
fi

log "START: refresh attempt for week $ISO_WEEK ($DATE)."

# ---- 1. gather deterministic git facts (shell does this, not the LLM) -------
{
  echo "# Raw git facts — $DATE ($ISO_WEEK)"
  echo
  for repo in "${REPOS[@]}"; do
    d="$PROJECTS_ROOT/$repo"
    echo "## $repo"
    if [[ -d "$d/.git" ]]; then
      ( cd "$d" || exit
        echo '```'
        echo "last commit: $(git log -1 --format='%ci  %h  %s' 2>/dev/null)"
        unc=$(git status --porcelain 2>/dev/null | grep -c '^ M\|^MM\|^M ')
        unt=$(git status --porcelain 2>/dev/null | grep -c '^??')
        echo "uncommitted-modified: $unc   untracked: $unt"
        echo "--- recent commits (14d) ---"
        git log --since='14 days ago' --oneline 2>/dev/null | head -20
        echo "--- status (porcelain) ---"
        git status --porcelain 2>/dev/null | head -40
        echo '```'
      )
    else
      echo "(not a git repo)"
    fi
    echo
  done
  echo "## New folders in $PROJECTS_ROOT (dirs only)"
  echo '```'
  ls -1d "$PROJECTS_ROOT"/*/ 2>/dev/null | xargs -n1 basename 2>/dev/null
  echo '```'
} > "$FACTS_FILE" 2>/dev/null
log "facts gathered → $FACTS_FILE"

# ---- 2. build the prompt from template + run headless Claude ----------------
PROMPT="$(sed -e "s|{{DATE}}|$DATE|g" -e "s|{{FACTS_FILE}}|$FACTS_FILE|g" "$PROMPT_TEMPLATE")"

CLAUDE_OK=0
if [[ -x "$CLAUDE_BIN" ]]; then
  # acceptEdits lets it write the two report/status files unattended; the prompt
  # forbids editing boards or sibling repos. 15-min ceiling so a hang can't wedge the timer.
  if timeout 900 "$CLAUDE_BIN" -p "$PROMPT" \
        --permission-mode acceptEdits \
        >> "$LOG_FILE" 2>&1; then
    CLAUDE_OK=1
  else
    log "claude exited non-zero (or timed out)."
  fi
else
  log "ERROR: claude binary not found at $CLAUDE_BIN"
fi

# ---- 3. verify the report was actually produced -----------------------------
REPORT_FILE="$REPORT_DIR/$DATE.md"
if [[ "$CLAUDE_OK" -eq 1 && -s "$REPORT_FILE" ]]; then
  # SUCCESS
  echo "$ISO_WEEK" > "$STAMP_FILE"
  echo "0" > "$STATE_FILE"
  log "SUCCESS: report written → $REPORT_FILE"
  # (Claude already wrote REFRESH-STATUS.md = OK; ensure it exists as a fallback.)
  if ! grep -q "Refresh Status: OK" "$STATUS_FILE" 2>/dev/null; then
    printf '# Refresh Status: OK\nLast successful refresh: %s\nLatest report: reports/refresh/%s.md\nNext scheduled: Friday (with Sun/Mon fallback)\n' \
      "$DATE" "$DATE" > "$STATUS_FILE"
  fi
  exit 0
fi

# ---- 4. FAILURE path: no stamp (so a fallback day retries) + notify ---------
FAILS=$(( $(cat "$STATE_FILE" 2>/dev/null || echo 0) + 1 ))
echo "$FAILS" > "$STATE_FILE"
log "FAILURE: attempt #$FAILS for week $ISO_WEEK — report not produced."

# Fallback report from raw facts so there's still SOMETHING to look at.
if [[ ! -s "$REPORT_FILE" ]]; then
  { echo "# Refresh FAILED — $DATE ($ISO_WEEK), attempt #$FAILS"; echo
    echo "The reconciliation step did not complete (Claude unreachable, timed out, or errored)."
    echo "Raw git facts were still captured below; run the refresh manually to get the narrative."
    echo; cat "$FACTS_FILE" 2>/dev/null; } > "$REPORT_FILE"
fi

# Primary notification channel: the status file (surfaced at next Claude session start).
{
  echo "# Refresh Status: ⚠️ FAILED"
  echo
  echo "The weekly product-os refresh TRIED to run but did not complete."
  echo
  echo "- When: $NOW"
  echo "- Week: $ISO_WEEK"
  echo "- Consecutive failed attempts this week: $FAILS"
  echo "- It will retry automatically on the next fallback day (Fri → Sun → Mon)."
  echo "- Raw facts + partial report: reports/refresh/$DATE.md"
  echo "- Full log: reports/refresh/refresh.log"
  echo
  echo "To run it by hand now:  bash $PROJECT_DIR/scripts/weekly-refresh.sh --force"
} > "$STATUS_FILE"

# Best-effort desktop toast (no-op if notify-send isn't installed).
if command -v notify-send >/dev/null 2>&1; then
  notify-send -u critical "product-os refresh failed" \
    "Attempt #$FAILS for $ISO_WEEK. Will retry Fri/Sun/Mon. See REFRESH-STATUS.md." 2>/dev/null || true
fi

exit 1
