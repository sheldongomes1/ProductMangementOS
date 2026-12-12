#!/usr/bin/env python3
"""Collect muse's daily build ideas from every repo into one inbox: ideas/INDEX.md.

- Repos are discovered with `gh repo list <owner>`; each repo's build-ideas/ folder is listed
  on GitHub's default branch, so no local clone or working tree is touched.
- ideas/build-ideas.json is the source of truth for triage. One row per idea file, keyed by
  repo + file. Re-runs only ADD rows (decision "new"); decision, why, cluster and shipped are
  yours and are never overwritten.
- ideas/INDEX.md is regenerated from the JSON every run. Edit the JSON, not the INDEX.

Decisions: new -> build | next | park | kill | dup.
  build  = in progress (WIP limit 2-3; mirrored as a Tasks/gh-* item on PortfolioBoard)
  next   = first in line when a build slot frees up
  park   = good, not now        kill = won't do (reason in `why`)
  dup    = same idea as another row (`why` names it)
When a build ships, put the PR/commit URL in `shipped`.

Failure handling (runs unattended from systemd, see product-os-ideas.timer):
  Any GitHub error other than "folder not found" aborts the run with exit 1. So does a repo
  that HAD ideas and now returns 404, or an empty repo list. An expired token or rate limit
  therefore fails loudly and never looks like "0 new ideas". Every run, success or failure,
  writes ideas/SYNC-STATUS.md; the product-os session startup flags FAILED or a stale
  last-success. JSON and INDEX are written atomically (temp file + rename).

Usage: python3 scripts/sync_build_ideas.py [--dry-run]
"""
import base64
import json
import os
import re
import subprocess
import sys
import traceback
from collections import Counter
from datetime import datetime
from pathlib import Path

OWNER = "sheldongomes1"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "ideas" / "build-ideas.json"
INDEX = ROOT / "ideas" / "INDEX.md"
STATUS = ROOT / "ideas" / "SYNC-STATUS.md"
DRY = "--dry-run" in sys.argv
ORDER = ["build", "next", "new", "park", "dup", "kill"]


class SyncError(Exception):
    pass


class NotFound(Exception):
    pass


def gh(*args):
    try:
        out = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise SyncError(f"gh {' '.join(args[:3])}: {e}")
    if out.returncode != 0:
        err = (out.stderr or out.stdout).strip()
        if "HTTP 404" in err or "Not Found" in err:
            raise NotFound(err)
        raise SyncError(f"gh {' '.join(args[:3])} failed (exit {out.returncode}): {err[:300]}")
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError as e:
        raise SyncError(f"gh {' '.join(args[:3])} returned non-JSON: {e}")


def write_atomic(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def title_of(text, fname):
    for pat in (r"\*\*Build idea for today\*\*\s*[—-]\s*(.+)", r"Title:\s*`\[build\]\s*(.+?)`",
                r"^#\s+(.+)$"):
        m = re.search(pat, text, re.M)
        if m:
            return m.group(1).strip()
    return fname


def collect_new(rows, stats):
    seen = {(r["repo"], r["file"]) for r in rows}
    known_repos = {r["repo"] for r in rows}
    repos = gh("repo", "list", OWNER, "--limit", "200", "--json", "name")
    if not repos:
        raise SyncError(f"gh repo list {OWNER} returned no repos")
    stats["repos"] = len(repos)
    added = []
    for repo in repos:
        name = repo["name"]
        try:
            listing = gh("api", f"repos/{OWNER}/{name}/contents/build-ideas")
        except NotFound:
            if name in known_repos:
                raise SyncError(f"{name}/build-ideas/ returned 404 but {name} has ideas on record "
                                "(folder renamed, deleted or default branch changed?)")
            continue
        if not isinstance(listing, list):
            raise SyncError(f"{name}/build-ideas is not a directory listing")
        on_github = {f"build-ideas/{f['name']}" for f in listing if f["name"].endswith(".md")}
        stats["files"] += len(on_github)
        for r in rows:
            if r["repo"] == name and r["file"] not in on_github:
                stats["warnings"].append(f"{name}/{r['file']} is on record but no longer on GitHub")
        for f in listing:
            path = f"build-ideas/{f['name']}"
            if not f["name"].endswith(".md") or (name, path) in seen:
                continue
            blob = gh("api", f"repos/{OWNER}/{name}/contents/{path}")
            text = base64.b64decode(blob.get("content", "")).decode("utf-8", "replace")
            date = (re.search(r"\d{4}-\d{2}-\d{2}", f["name"]) or [""])[0]
            added.append({"file": path, "date": date, "repo": name, "id": date,
                          "title": title_of(text, f["name"]), "what": "", "google_hook": "",
                          "pattern": "", "next_step": "", "effort": "", "depends_on_preview": False,
                          "notes": "", "cluster": "", "decision": "new", "why": "", "shipped": ""})
    return added


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def render(rows):
    c = Counter(r["decision"] for r in rows)
    out = ["# Build-ideas inbox",
           "",
           "Generated by `scripts/sync_build_ideas.py` from `ideas/build-ideas.json`. "
           "Edit decisions in the JSON, then re-run. Do not hand-edit this file.",
           "",
           "**" + " · ".join(f"{k}: {c[k]}" for k in ORDER if c[k]) + f"** (total {len(rows)})",
           ""]
    for dec in ORDER:
        group = sorted((r for r in rows if r["decision"] == dec), key=lambda r: (r["cluster"] or "~", r["date"]))
        if not group:
            continue
        out += [f"## {dec}", "", "| Date | Repo | Idea | Cluster | Effort | Why / next step | Shipped |",
                "|---|---|---|---|---|---|---|"]
        for r in group:
            url = f"https://github.com/{OWNER}/{r['repo']}/blob/main/{r['file']}"
            why = r["why"] if dec != "build" and dec != "next" else f"{r['why']} **Next:** {r['next_step']}"
            pv = " ⚠preview" if r.get("depends_on_preview") else ""
            out.append(f"| {r['date']} | {r['repo']} | [{cell(r['title'])}]({url}){pv} | {r['cluster']} "
                       f"| {r['effort']} | {cell(why)} | {r['shipped']} |")
        out.append("")
    return "\n".join(out)


def last_success():
    if STATUS.exists():
        m = re.search(r"^Last success: (.+)$", STATUS.read_text(), re.M)
        if m:
            return m.group(1).strip()
    return "never"


def write_status(ok, now, stats, rows=None, added=(), error=""):
    if DRY:
        return
    lines = [f"# Ideas Sync Status: {'OK' if ok else 'FAILED'}",
             f"Last run: {now}",
             f"Last success: {now if ok else last_success()}"]
    if ok:
        awaiting = sum(1 for r in rows if r["decision"] == "new")
        lines += [f"Repos scanned: {stats['repos']}; idea files on GitHub: {stats['files']}",
                  f"New this run: {len(added)}; awaiting triage (decision \"new\"): {awaiting}"]
        lines += [f"- new: {r['date']} {r['repo']}: {r['title']}" for r in added]
        lines += [f"Warning: {w}" for w in stats["warnings"]]
    else:
        lines += ["", f"Error: {error}", "",
                  "Fix the cause, then re-run: `python3 scripts/sync_build_ideas.py` "
                  "(or `systemctl --user start product-os-ideas.service`).",
                  "Log: `journalctl --user -u product-os-ideas.service -n 50`"]
    write_atomic(STATUS, "\n".join(lines) + "\n")


def main():
    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    stats = {"repos": 0, "files": 0, "warnings": []}
    try:
        rows = json.loads(DATA.read_text()) if DATA.exists() else []
        added = collect_new(rows, stats)
        for r in added:
            print(f"new: {r['date']} {r['repo']} {r['title']}")
        for w in stats["warnings"]:
            print(f"warning: {w}")
        print(f"{len(added)} new idea(s); {len(rows) + len(added)} total; "
              f"{stats['repos']} repos, {stats['files']} idea files on GitHub")
        if DRY:
            return 0
        rows += added
        rows.sort(key=lambda r: r["date"])
        write_atomic(DATA, json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
        write_atomic(INDEX, render(rows) + "\n")
        write_status(True, now, stats, rows, added)
        return 0
    except Exception as e:  # anything unexpected must still be recorded, never swallowed
        msg = str(e) if isinstance(e, SyncError) else traceback.format_exc(limit=3)
        print(f"SYNC FAILED: {msg}", file=sys.stderr)
        write_status(False, now, stats, error=msg.strip())
        return 1


if __name__ == "__main__":
    sys.exit(main())
