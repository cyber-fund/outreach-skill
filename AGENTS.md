# outreach-skill

This repo ships one Agent Skill: `skills/outreach/`. It is also discoverable at
`.agents/skills/` (a symlink) so Codex finds it when working inside this repo.

To use the skill here: `/outreach <linkedin-url>` in Claude Code or Cowork,
`$outreach` in Codex.

To work on the skill:

- The entry point is `skills/outreach/SKILL.md`. Keep it lean; the ban lists and
  style rules live in `references/bans.md`, the fetch logic in `scripts/fetch.py`.
- SKILL.md frontmatter must stay within the Agent Skills spec fields (`name`,
  `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) so the
  skill stays portable across Claude Code, Cowork, Codex, and claude.ai uploads.
- `scripts/fetch.py` reads `LINKDAPI_API_KEY` from the environment or a project
  `.env` and caches raw profiles to `tmp/outreach/`. Both are gitignored — never
  commit the key or the scraped data.
- Bump `version` in `.claude-plugin/plugin.json`,
  `.claude-plugin/marketplace.json`, and the SKILL.md `metadata` together.
