# kloth system check · 30 Nov 2026

Run from a cloud session (environment "Kloth", repo `davidkrishnan-co/kloth`).
No computer was attached, so nothing on the Mac could be checked directly.

| # | Check | Result |
|---|---|---|
| 1 | Context across devices | **Partial.** Fine in git, but the vault and CLAUDE.md rule aren't on `main` |
| 2 | Two-way GitHub sync | **Pass** |
| 3 | Obsidian vault with GitHub sync | **Fail.** Vault exists, but nothing syncs it |
| 4 | Kloth folder in Cowork Files | **Not checked.** Needs the Mac |
| 5 | One-way valve | **Pass**, with 2 bugs and 2 config gaps |

## 1. Context across devices
- Cloud environment "Kloth": personal, network unrestricted, repo attached, no setup script, no secrets. OK.
- Context that travels is whatever is in git (`CLAUDE.md`, `claude-sessions/`). Claude's project
  auto-memory is per machine *and* per folder path, so it doesn't sync between the cloud and the Mac.
  No auto-memory exists yet in the cloud.
- **Gap:** all the brand-audit work (76-note vault, HANDOFF, the "launch from Cowork Files/Kloth"
  CLAUDE.md rule) is only on branch `claude/eloquent-noether-54kj8b`, with **no PR** and not merged.
  New sessions start from `main`, so they don't see any of it.

## 2. Two-way GitHub sync: pass
- GitHub tools are linked as `davidkrishnan-co`, the correct account (the HANDOFF flagged a wrong-account risk).
- Container → GitHub: commit `7b37699` pushed.
- GitHub → container: commit `5fc5b1c`, made through the GitHub API, then pulled here with a fast-forward.
- The HTTP 403 push failures in the HANDOFF didn't happen this time.

## 3. Obsidian with GitHub sync: fail
- The vault is at `claude-sessions/2026-11-30-brand-audit/Kloth/`, with `.obsidian/` holding only core
  settings (inbox, assets, templates).
- There's no git-sync plugin (no `community-plugins.json`, no `plugins/obsidian-git`), so Obsidian
  edits don't reach GitHub.
- The HANDOFF says the Mac copy at `Cowork Files/Kloth` is a *copy*. If it isn't a git clone of this
  repo, it drifts from GitHub with every edit on either side.
- The vault is nested four levels down under a dated session folder. That's awkward as a long-lived
  vault root.

## 4. Cowork Files/Kloth: not checked
No computer is attached to this session, and the list of shared folders is empty. To check it, run
`claude remote-control` in that folder on the Mac, or work from the Claude Desktop app there.

## 5. One-way valve
`valve_test.py`, in this folder, feeds 34 sample tool calls to the hook: **32/32 pass**, plus 2 known
gaps. The live hook also blocked this session's own test command because the command named another
repository.

Bugs found:
1. **Absolute paths with spaces are falsely denied in Bash redirects**, e.g.
   `echo > "/Users/…/Cowork Files/Kloth/x.md"`. The redirect regex stops at the first space, so on the
   Mac any absolute-path redirect into the repo is wrongly refused. cp/mv and relative paths are fine.
2. **Heredoc text is still scanned for GitHub repos.** The first `check_github_text(cmd)` runs before
   heredoc bodies are stripped, so a commit message that mentions another repo's URL is blocked. This
   fails closed: it's a nuisance, not a leak.

Known gaps (best-effort parsing, by design):
- Bash writes through interpreters (`python -c "open(...)"`) and outbound `curl -d` aren't caught.

Config gaps (outward flow not mechanically blocked):
- The deny list doesn't cover the session-spawning and task tools available in the desktop/cloud app
  (`mcp__ccd_session__spawn_task`, `mcp__ccd_session__start_session`), nor the
  `mcp__claude-code-remote__*` tools that steer or interrupt other sessions or create scheduled tasks.
- The Claude Docs connector (`mcp__Claude_Docs__*`) and the Artifact tool were still available here,
  despite `disableClaudeAiConnectors`. Either one can publish kloth content to claude.ai.
