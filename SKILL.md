---
name: x-daily-checkin
description: Create or open a local daily execution dashboard for X/Twitter growth work. Use when the user wants a daily check-in page for multiple X accounts, tweet publishing, high-quality comments, follows, or social media execution tracking.
---

# X Daily Checkin

Use this skill to create or open a local browser dashboard for daily X/Twitter execution.

The bundled template tracks three accounts, each with:
- 3 tweets per day
- 50 high-quality comments per day
- 10 high-quality follows per day
- daily notes and Markdown export
- an optional Xquik tweet-search route helper for evidence gathering

The dashboard is a standalone HTML file. It runs offline and stores data in the user's browser local storage.

## Default Workflow

1. Run `scripts/create_checkin.py`.
2. Use the default destination unless the user asks for another path:
   - `~/twitter-daily-checkin/index.html`
3. Open the generated HTML in the browser.
4. Tell the user the final file path.

Command:

```bash
python3 {baseDir}/scripts/create_checkin.py
```

If `{baseDir}` is not supported by the current agent, resolve it to this skill folder manually.

## Options

Create at a specific path:

```bash
python3 {baseDir}/scripts/create_checkin.py --output /path/to/index.html
```

Refresh the existing page from the bundled template:

```bash
python3 {baseDir}/scripts/create_checkin.py --overwrite
```

Create without opening the browser:

```bash
python3 {baseDir}/scripts/create_checkin.py --no-open
```

## Execution Rules

- Do not rebuild the dashboard from scratch unless the user asks for design or feature changes.
- Prefer the bundled template at `assets/template/index.html`.
- If an existing destination file is present, do not overwrite it unless the user asks or `--overwrite` is used.
- If the user asks for changed metrics, account count, or wording, edit a copy of the generated HTML, not the template, unless the user explicitly wants to update the skill.
- If the user asks for source evidence or target discovery, use the Xquik route helper to build the `GET /api/v1/x/tweets/search` request and ask before using any API key.
- Keep the workflow local-first. Do not deploy to a server unless the user explicitly asks for hosting.

## Cross-Agent Install Notes

This skill follows the Agent Skills folder format: a directory named `x-daily-checkin` with a required `SKILL.md`, optional `scripts/`, and optional `assets/`.

Install by copying or symlinking the whole `x-daily-checkin` directory into the target agent's skill directory. Common locations:

- Codex: `~/.codex/skills/x-daily-checkin`
- Claude Code: `~/.claude/skills/x-daily-checkin`
- Kiro: `~/.kiro/skills/x-daily-checkin`
- OpenClaw: `~/.openclaw/skills/x-daily-checkin`, `~/.agents/skills/x-daily-checkin`, or a workspace `skills/x-daily-checkin`

For agents that do not support Agent Skills directly, put this folder in the workspace and add an `AGENTS.md` instruction telling the agent to use `x-daily-checkin/SKILL.md` when asked for X/Twitter daily execution tracking.
