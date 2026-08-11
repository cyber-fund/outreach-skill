# Outreach

Turn a LinkedIn profile into a sharp, personalized cold outreach message under
300 characters — one that leads with the person's actual work, not a template.

## How it runs

```
/outreach <linkedin-url-or-username> ["what you're offering or looking for"]
```

The skill:

1. **Fetches** the profile + recent posts (via the `linkdapi` API).
2. **Extracts signals** — named projects, positions taken in their own posts,
   stated problems — and separates authored content from reshares.
3. **Depth gate** — if it can't find at least two specific, nameable signals, it
   blocks rather than shipping a generic message.
4. **Drafts** three structurally distinct variants, runs them through strict ban
   lists and verification gates (character count, specificity, sourcing), and
   selects one.

Output is the ready-to-paste message plus the sources each claim traces to.

## Install

Ships as a one-command plugin for Claude Code / Cowork / Codex, and as a portable
[Agent Skill](https://agentskills.io) folder for everything else.

**Claude Code / Claude Cowork**

```
/plugin marketplace add cyber-fund/outreach-skill
/plugin install outreach@outreach-plugins
```

Then run `/outreach <linkedin-url>`.

**Codex**

Settings → Plugins → **Add plugin marketplace** → paste
`cyber-fund/outreach-skill` (leave Git ref on `main`) → **Add marketplace** →
install **outreach**. Then invoke `$outreach`.

**Manual / any Agent Skills runtime** — clone the repo and copy `skills/outreach`
into your `~/.claude/skills/`, or point your agent at `skills/outreach/`.

## Setup

The fetch step needs:

- `LINKDAPI_API_KEY` in your environment or a project `.env` (never commit it —
  see `.gitignore`).
- The `linkdapi` package in your project venv: `uv pip install linkdapi`.

## Notes

- Fetched profiles/posts are cached to `tmp/outreach/` (gitignored) — that's
  scraped personal data; keep it local.
- Automated LinkedIn fetching is subject to LinkedIn's terms and sends target
  data through a third party (`linkdapi`); use accordingly.

## Credits

Built at [cyber.fund](https://cyber.fund). MIT license.
