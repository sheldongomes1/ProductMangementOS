#!/usr/bin/env python3
"""One-way mirror of GitHub issues into product-os (GitHub is the source of truth).

- Repos are discovered with `gh repo list <owner>`, so new repos are picked up automatically.
- Each issue maps to one stable file: Tasks/gh-<repo>-<n>.md (or Tasks/archive/ once closed).
  Re-runs are idempotent: only the gh_* frontmatter fields and the title are refreshed;
  status, priority, Next Actions and the Progress Log are yours and are never overwritten.
- Closed on GitHub -> status d + moved to Tasks/archive/. Reopened -> back to Tasks/, status n.
- linkedin-coach issues labelled `network` become outreach tasks AND are indexed in one contacts list:
  Knowledge/google-network-targets.md (only the block between the gh-sync markers is rewritten).

Usage: python3 scripts/sync_github_issues.py [--dry-run]
"""
import json
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

OWNER = "sheldongomes1"
ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "Tasks"
ARCHIVE = TASKS / "archive"
CONTACTS = ROOT / "Knowledge" / "google-network-targets.md"
LOG = ROOT / "reports" / "refresh" / "github-sync.log"
START, END = "<!-- gh-sync:start -->", "<!-- gh-sync:end -->"
DRY = "--dry-run" in sys.argv
TODAY = date.today().isoformat()


def gh(*args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def q(s):
    # JSON strings are valid YAML double-quoted scalars.
    return json.dumps(s, ensure_ascii=False)


def is_contact(repo, labels):
    return repo == "linkedin-coach" and "network" in labels


def split_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (m.group(1), text[m.end():]) if m else (None, text)


def set_field(fm, key, value):
    line = f"{key}: {value}"
    if re.search(rf"^{key}:", fm, re.M):
        return re.sub(rf"^{key}:.*$", lambda _: line, fm, count=1, flags=re.M)
    return fm + "\n" + line


def get_field(fm, key):
    m = re.search(rf"^{key}:\s*(.*)$", fm, re.M)
    return m.group(1).strip() if m else None


def new_task(repo, iss, labels):
    title = re.sub(r"^\[\w+\]\s*", "", iss["title"])
    is_bug = "bug" in labels
    contact = is_contact(repo, labels)
    body = (iss.get("body") or "").strip()
    if len(body) > 2000:
        body = body[:2000].rstrip() + "\n\n…(truncated, see GitHub)"
    fm = "\n".join([
        f"title: {q(title)}",
        f"category: {'outreach' if contact else 'technical'}",
        f"priority: {'P1' if is_bug else 'P2'}",
        "status: n",
        f"created_date: {iss['createdAt'][:10]}",
        f"goal_ref: {'Goal 1 (Google PM Readiness)' if contact else 'Goal 2 (AI Product Portfolio)'}",
        "source: github",
        f"gh_repo: {repo}",
        f"gh_issue: {iss['number']}",
        f"gh_url: {iss['url']}",
        f"gh_state: {iss['state'].lower()}",
        f"gh_labels: {q(', '.join(labels))}",
        f"gh_updated: {iss['updatedAt'][:10]}",
    ])
    quoted = "\n".join("> " + l if l else ">" for l in body.splitlines()) or "> (no description)"
    actions = ("- [ ] Engage with a recent post (comment with substance)\n"
               "- [ ] Send connection note using the outreach angle above\n"
               "- [ ] Log reply / next step here; close the GitHub issue when done"
               if contact else "- [ ] Triage: keep, schedule, or close on GitHub")
    see_also = " Indexed in [[google-network-targets]]." if contact else ""
    return (f"---\n{fm}\n---\n\n# {title}\n\n## Context\n"
            f"Mirrored from GitHub [{repo}#{iss['number']}]({iss['url']}). "
            f"GitHub is the source of truth; close the issue there to archive this task.{see_also}\n\n"
            f"{quoted}\n\n## Next Actions\n{actions}\n\n"
            f"## Progress Log\n- {TODAY}: Imported from GitHub.\n")


def sync_task(repo, iss, labels, stats):
    name = f"gh-{repo}-{iss['number']}.md"
    live, arch = TASKS / name, ARCHIVE / name
    path = live if live.exists() else arch if arch.exists() else None
    closed = iss["state"].upper() == "CLOSED"

    if path is None:
        if closed:
            return  # never seen while open; nothing to mirror
        stats["created"] += 1
        if not DRY:
            live.write_text(new_task(repo, iss, labels))
        return

    fm, rest = split_frontmatter(path.read_text())
    if fm is None:
        stats["skipped"] += 1
        return
    before = fm
    fm = set_field(fm, "title", q(re.sub(r"^\[\w+\]\s*", "", iss["title"])))
    fm = set_field(fm, "gh_state", iss["state"].lower())
    fm = set_field(fm, "gh_labels", q(", ".join(labels)))
    fm = set_field(fm, "gh_updated", iss["updatedAt"][:10])
    target, note = path, None
    if closed and path == live:
        fm, target, note = set_field(fm, "status", "d"), arch, "Closed on GitHub; archived."
        stats["archived"] += 1
    elif not closed and path == arch:
        fm, target, note = set_field(fm, "status", "n"), live, "Reopened on GitHub; restored."
        stats["restored"] += 1
    elif fm != before:
        stats["updated"] += 1
    if fm == before and target == path:
        return
    if note:
        rest = rest.rstrip("\n") + f"\n- {TODAY}: {note}\n"
    if not DRY:
        path.write_text(f"---\n{fm}\n---\n{rest}")
        if target != path:
            path.rename(target)


def body_field(body, label):
    m = re.search(rf"\*\*{label}:\*\*\s*(.+)", body or "")
    return m.group(1).strip().replace("|", "/") if m else ""


def first_angle(body):
    # Most contacts list angles as bullets under "**Value-add angles:**"; take the first, trimmed.
    m = re.search(r"\*\*Value-add angles:\*\*\s*\n\s*[-*]\s*(.+)", body or "")
    if not m:
        return ""
    s = m.group(1).strip().replace("|", "/")
    return s if len(s) <= 160 else s[:157].rstrip() + "…"


def render_contacts(contacts):
    rows = ["| Contact | Outreach angle | Outreach status | Issue |", "|---|---|---|---|"]
    for c in sorted(contacts, key=lambda c: (c["state"] != "OPEN", c["title"])):
        title = re.sub(r"^\[\w+\]\s*", "", c["title"]).replace("|", "/")
        status = "done (closed)" if c["state"] != "OPEN" else body_field(c["body"], "Outreach status") or "open"
        angle = body_field(c["body"], "Outreach angle") or first_angle(c["body"])
        rows.append(f"| [[gh-linkedin-coach-{c['number']}\\|{title}]] | {angle} "
                    f"| {status} | [#{c['number']}]({c['url']}) |")
    return f"{START}\n_Synced {TODAY} from linkedin-coach issues labelled `network`. Close an issue on GitHub to mark the contact done._\n\n" + "\n".join(rows) + f"\n{END}"


def write_contacts(contacts):
    block = render_contacts(contacts)
    if CONTACTS.exists():
        text = CONTACTS.read_text()
        if START in text and END in text:
            text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
        else:
            text = text.rstrip("\n") + "\n\n" + block + "\n"
    else:
        text = ("# Google Network Targets\n\nWarm-intro targets for the long-term Google goal. "
                "Linked from [[google-network-building]]. Add your own notes outside the synced block.\n\n"
                f"{block}\n")
    if not DRY:
        CONTACTS.write_text(text)


def main():
    stats = dict(repos=0, created=0, updated=0, archived=0, restored=0, skipped=0, contacts=0)
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    repos = gh("repo", "list", OWNER, "--limit", "200", "--no-archived",
               "--json", "name,hasIssuesEnabled")
    contacts = []
    for r in repos:
        if not r["hasIssuesEnabled"]:
            continue
        repo = r["name"]
        issues = gh("issue", "list", "-R", f"{OWNER}/{repo}", "--state", "all", "--limit", "1000",
                    "--json", "number,title,state,labels,createdAt,updatedAt,url,body")
        stats["repos"] += 1
        for iss in issues:
            labels = [l["name"] for l in iss["labels"]]
            if is_contact(repo, labels):
                contacts.append(iss)
            sync_task(repo, iss, labels, stats)
    if contacts:
        stats["contacts"] = len(contacts)
        write_contacts(contacts)
    line = f"{datetime.now().isoformat(timespec='seconds')} {'DRY ' if DRY else ''}OK " + \
           " ".join(f"{k}={v}" for k, v in stats.items())
    print(line)
    if not DRY:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as f:
            f.write(line + "\n")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        msg = f"{datetime.now().isoformat(timespec='seconds')} FAILED gh {' '.join(e.cmd[1:4])}: {e.stderr.strip()[:300]}"
        print(msg, file=sys.stderr)
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as f:
            f.write(msg + "\n")
        sys.exit(1)
