# x-daily-checkin

Agent Skill for creating and opening a local daily execution dashboard for X/Twitter growth work.

The dashboard tracks three accounts:

- 3 tweets per account per day
- 50 high-quality comments per account per day
- 10 high-quality follows per account per day
- optional Xquik tweet-search route for finding evidence and interaction targets
- daily notes and Markdown export

It runs as a standalone local HTML file and stores data in browser local storage.

## Install

Clone the skill:

```bash
git clone https://github.com/samya36/x-daily-checkin.git
```

Install for Codex:

```bash
mkdir -p ~/.codex/skills
cp -R x-daily-checkin ~/.codex/skills/
```

Install for Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -R x-daily-checkin ~/.claude/skills/
```

Install for Kiro:

```bash
mkdir -p ~/.kiro/skills
cp -R x-daily-checkin ~/.kiro/skills/
```

Install for Hermes:

```bash
mkdir -p ~/.hermes/skills
cp -R x-daily-checkin ~/.hermes/skills/
```

Install for OpenClaw:

```bash
mkdir -p ~/.openclaw/skills
cp -R x-daily-checkin ~/.openclaw/skills/
```

Shared Agent Skills location:

```bash
mkdir -p ~/.agents/skills
cp -R x-daily-checkin ~/.agents/skills/
```

## Use

Ask the agent:

```text
Use $x-daily-checkin to create or open my daily X/Twitter check-in dashboard.
```

In clients that expose skills as slash commands:

```text
/x-daily-checkin
```

The generated dashboard defaults to:

```text
~/twitter-daily-checkin/index.html
```

## Manual Run

From the skill directory:

```bash
python3 scripts/create_checkin.py
```

Create without opening the browser:

```bash
python3 scripts/create_checkin.py --no-open
```

Refresh an existing dashboard from the bundled template:

```bash
python3 scripts/create_checkin.py --overwrite
```
