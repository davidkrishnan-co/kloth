# kloth: one-way valve

This repository is cordoned off from every other project and client.
Information can flow **in**; nothing flows **out**.

## In (allowed)

- Anything the user pastes, uploads or points you at.
- Reading the web, docs and public sources for this work.

## Out (not allowed)

- Do not write files anywhere outside this repository. All outputs go in the
  repo, normally under `claude-sessions/<date>-<topic>/`.
- Do not save anything about kloth to user-level memory, `~/.claude/CLAUDE.md`,
  user settings, user skills, agents or commands. Project-scoped auto-memory
  for this repo is fine; it only loads in kloth sessions.
- Do not message, start or steer other Claude sessions.
- GitHub is limited to `davidkrishnan-co/kloth`. Do not clone, read, search,
  attach or push to any other GitHub repository; scope every GitHub search
  with `repo:davidkrishnan-co/kloth`. Push only to this repo's `origin`.
  The rest of the internet is fine to read from.
- Do not send kloth content to external services (connectors, webhooks, APIs,
  paste sites, URLs or query strings). Web requests are for fetching inputs,
  never for carrying kloth information out.
- Do not mention other projects or clients here, and do not carry kloth
  context into work for anyone else.

## Terminal commands for the user

Only when a reply gives the user actual terminal commands to run on their Mac,
make this the first command in that list:

```bash
cd "/Users/davidkrishnan/Documents/Cowork Files/Kloth" && claude
```

If a reply has no Mac terminal commands, leave it out. Don't add it as a
reminder, a sign-off or "for later", and don't end replies with stock
closing lines such as "What are your new updates?".

## Enforcement

`.claude/settings.json` backs this up mechanically: a PreToolUse hook
(`.claude/hooks/one-way-valve.py`) refuses writes outside the repo, new git
remotes, pushes to anything but `origin`, and any GitHub access (git, `gh`,
GitHub tools, web fetches) that names another repository; deny rules block cross-session
messaging, attaching other repos, and edits to user-level Claude config;
claude.ai connectors are disabled for this project. Do not weaken these
settings unless the user asks directly.
