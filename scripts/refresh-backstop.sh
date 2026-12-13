#!/bin/sh
# OnFailure backstop for product-os-refresh.service. weekly-refresh.sh records its own failures
# in REFRESH-STATUS.md (with the attempt count the session startup reads); this covers what it
# can't (killed by timeout, crash before that step). If the file already says FAILED, keep the
# script's more detailed message. Lives in a file, not inline in ExecStart, because systemd
# rewrites $ and % in unit lines before the shell sees them.
f=/home/sheldongomes/AIProjects/product-os/REFRESH-STATUS.md
grep -q "Refresh Status: .*FAILED" "$f" 2>/dev/null && exit 0
cat > "$f.tmp" <<MSG
# Refresh Status: FAILED (systemd backstop)
The refresh service failed at $(date '+%Y-%m-%d %H:%M %Z') before the script could record why.
See reports/refresh/refresh.log and re-run: bash scripts/weekly-refresh.sh --force
MSG
mv "$f.tmp" "$f"
command -v notify-send >/dev/null 2>&1 && notify-send -u critical "product-os refresh failed" "systemd backstop: see REFRESH-STATUS.md"
exit 0
