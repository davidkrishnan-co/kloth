#!/usr/bin/env python3
"""One-way valve for the kloth project (PreToolUse hook).

Information may flow INTO kloth sessions, and outputs may be written INSIDE
this repository, but nothing a session writes may land anywhere that other
projects or clients can read.

Allowed write locations (everything else is denied):
  * this repository ($CLAUDE_PROJECT_DIR)
  * this project's own Claude Code state, keyed by the project path:
      ~/.claude/projects/<project-key>/   (project-scoped auto-memory)
      /tmp/claude-*/<project-key>/        (session scratchpad; on macOS also
                                           /private/tmp/... and $TMPDIR)

File tools (Write, Edit, NotebookEdit) are checked exactly. Bash commands are
checked best-effort: redirects, tee, cp/mv/rsync/ln/install targets, and git
remote changes or pushes to anything other than this repo's origin.

GitHub is limited to this one repository (ALLOWED_REPO): git/gh commands and
GitHub URLs in Bash, GitHub MCP tools and WebFetch of GitHub URLs that name any
other repository are denied, as are GitHub searches not scoped to this repo.
The rest of the network is not restricted.
"""
import json
import os
import re
import shlex
import sys


def deny(reason: str) -> None:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "kloth one-way valve: " + reason,
        }
    }))
    sys.exit(0)


def real(p: str) -> str:
    return os.path.realpath(os.path.expanduser(p))


def inside(path: str, root: str) -> bool:
    return path == root or path.startswith(root.rstrip("/") + "/")


ALLOWED_REPO = "davidkrishnan-co/kloth"

# owner/repo references to GitHub in free text (commands, URLs, queries).
GITHUB_REPO_PATTERNS = [
    r"(?:github\.com|githubusercontent\.com)[/:]([\w.-]+)/([\w.-]+)",
    r"api\.github\.com/repos/([\w.-]+)/([\w.-]+)",
    r"\brepos/([\w.-]+)/([\w.-]+)",                      # gh api repos/o/r
    r"(?:--repo[= ]|-R[= ]?)\s*([\w.-]+)/([\w.-]+)",     # gh --repo o/r
    r"\bgh\s+repo\s+\w+\s+([\w.-]+)/([\w.-]+)",          # gh repo clone o/r
    r"\brepo:([\w.-]+)/([\w.-]+)",                       # search qualifier
]
NON_REPO_OWNERS = {"orgs", "users", "settings", "apps", "login", "features",
                   "marketplace", "topics", "search", "notifications", "about"}


def foreign_repos(text: str):
    found = set()
    for pat in GITHUB_REPO_PATTERNS:
        for owner, name in re.findall(pat, text):
            name = re.sub(r"\.git$", "", name.rstrip("."))
            if owner.lower() in NON_REPO_OWNERS:
                continue
            if f"{owner}/{name}".lower() != ALLOWED_REPO:
                found.add(f"{owner}/{name}")
    return sorted(found)


def check_github_text(text: str) -> None:
    others = foreign_repos(text)
    if others:
        deny(f"GitHub access is limited to {ALLOWED_REPO}; this touches "
             + ", ".join(others) + ".")
    # Unscoped GitHub searches reach every repo the account can see.
    if re.search(r"\bsearch/(code|commits|issues|repositories)\b", text) and \
            f"repo:{ALLOWED_REPO}" not in text.lower():
        deny(f"GitHub searches must be scoped with repo:{ALLOWED_REPO}.")


payload = json.load(sys.stdin)
tool = payload.get("tool_name", "")
tool_input = payload.get("tool_input") or {}
cwd = payload.get("cwd") or os.getcwd()

project = real(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
key = re.sub(r"[^A-Za-z0-9]", "-", project)
allowed_roots = [project, real(os.path.join("~/.claude/projects", key))]
# macOS: /tmp -> /private/tmp, $TMPDIR -> /private/var/folders/<x>/<y>/T
allowed_patterns = [re.compile(
    r"^(?:/private)?(?:/tmp|/var/folders/[^/]+/[^/]+/T)/claude-[^/]+/"
    + re.escape(key) + r"(/|$)")]


def allowed(p: str) -> bool:
    if not os.path.isabs(os.path.expanduser(p)):
        p = os.path.join(cwd, p)
    rp = real(p)
    return any(inside(rp, r) for r in allowed_roots) or any(
        pat.match(rp) for pat in allowed_patterns
    )


if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
    target = tool_input.get("file_path") or tool_input.get("notebook_path")
    if target and not allowed(target):
        deny(f"writing to {target} is outside the kloth repository. "
             "Keep all kloth outputs inside the repo (e.g. claude-sessions/).")
    sys.exit(0)

if tool.startswith("mcp__github__"):
    owner, name = tool_input.get("owner"), tool_input.get("repo")
    if owner and name and f"{owner}/{name}".lower() != ALLOWED_REPO:
        deny(f"GitHub access is limited to {ALLOWED_REPO}, not {owner}/{name}.")
    if owner and not name and owner.lower() != ALLOWED_REPO.split("/")[0]:
        deny(f"GitHub access is limited to {ALLOWED_REPO}, not owner {owner}.")
    if "search" in tool:
        q = str(tool_input.get("query") or tool_input.get("q") or "")
        if f"repo:{ALLOWED_REPO}" not in q.lower():
            deny(f"GitHub searches must be scoped with repo:{ALLOWED_REPO}.")
    sys.exit(0)

if tool == "WebFetch":
    check_github_text(str(tool_input.get("url", "")))
    sys.exit(0)

if tool == "Bash":
    cmd = tool_input.get("command", "")
    check_github_text(cmd)

    # Git: no new remotes, no pushes anywhere but origin.
    if re.search(r"\bgit\b[^;&|]*\bremote\s+(add|set-url)\b", cmd):
        deny("adding or changing git remotes is blocked; kloth only pushes to its own origin.")
    for m in re.finditer(r"\bgit\b[^;&|]*?\bpush\b([^;&|]*)", cmd):
        args = [a for a in m.group(1).split() if not a.startswith("-")]
        if args and args[0] != "origin":
            deny(f"git push to '{args[0]}' is blocked; only 'origin' (this repo) is allowed.")

    # Drop heredoc bodies (e.g. commit messages) so their text isn't parsed
    # as shell syntax.
    cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\s*(?=\n|$)",
                 lambda m: m.group(0).split("\n", 1)[0], cmd, flags=re.S)

    check_github_text(cmd)

    # Redirects: > file, >> file (ignore fd duplication like 2>&1).
    targets = re.findall(r"(?<![<>&])>{1,2}[ \t]*([^\s;&|<>()]+)", cmd)
    try:
        tokens = shlex.split(cmd, posix=True)
    except ValueError:
        tokens = cmd.split()
    for i, tok in enumerate(tokens):
        base = os.path.basename(tok)
        if base == "tee":
            targets += [t for t in tokens[i + 1:] if not t.startswith("-")
                        and t not in ("|", ";", "&&", "||")][:1]
        if base in ("cp", "mv", "rsync", "ln", "install", "scp"):
            rest = []
            for t in tokens[i + 1:]:
                if t in ("|", ";", "&&", "||"):
                    break
                if not t.startswith("-"):
                    rest.append(t)
            if len(rest) >= 2:
                targets.append(rest[-1])
    for t in targets:
        t = t.strip("'\"")
        if not t or t.startswith("/dev/") or t.startswith("&"):
            continue
        if re.match(r"^[^/]*:", t):  # host:path or user@host:path
            deny(f"copying to remote destination '{t}' is blocked.")
        if not allowed(t):
            deny(f"this command writes to {t}, which is outside the kloth repository.")

sys.exit(0)
