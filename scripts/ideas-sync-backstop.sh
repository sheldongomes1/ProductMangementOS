#!/bin/sh
# OnFailure backstop for product-os-ideas.service. The sync script records every error it can
# catch in ideas/SYNC-STATUS.md; this covers what it can't (killed by timeout, crash at import,
# python missing). If the file already says FAILED, keep the script's more detailed message.
f=/home/sheldongomes/AIProjects/product-os/ideas/SYNC-STATUS.md
grep -q "Status: FAILED" "$f" 2>/dev/null && exit 0
last=$(sed -n 's/^Last success: //p' "$f" 2>/dev/null)
cat > "$f.tmp" <<MSG
# Ideas Sync Status: FAILED (systemd backstop)
Last run: $(date '+%Y-%m-%d %H:%M %Z')
Last success: ${last:-unknown}

The service failed before the script could record why (timeout, crash or missing python).
Log: journalctl --user -u product-os-ideas.service -n 50
Re-run: systemctl --user start product-os-ideas.service
MSG
mv "$f.tmp" "$f"
command -v notify-send >/dev/null 2>&1 && notify-send -u critical "build-ideas sync failed" "see product-os/ideas/SYNC-STATUS.md"
exit 0
