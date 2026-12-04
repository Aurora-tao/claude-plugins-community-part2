# Claude Plugins — Community (Part 2 of 2)

A split of [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community).

The upstream `marketplace.json` lists 2280 plugins, which exceeds the 2000-plugin limit
enforced by the Claude Desktop / Claude Code marketplace loader. The catalog was therefore
split into two repositories:

- [Part 1](https://github.com/Aurora-tao/claude-plugins-community-part1): plugins #1–1500 in upstream order
- **Part 2 (this repo):** the remaining 780 plugins (#1501–2280)

Every plugin in the upstream catalog has been submitted via [claude.ai](https://clau.de/plugin-directory-submission),
passed automated security scanning, and been approved for distribution.

## Using this marketplace (Claude Code)

```bash
claude plugin marketplace add Aurora-tao/claude-plugins-community-part2
claude plugin install <plugin-name>@claude-community-part2
```

## Auto-sync

This repo automatically tracks upstream new plugins via GitHub Actions
(`.github/workflows/sync-upstream.yml`), running every 6 hours and on manual
dispatch (Actions tab):

- New plugins in upstream are appended to `marketplace.json`.
- Existing entries are refreshed in place (SHA bumps / description edits).
- Local-directory plugins are re-copied from upstream so their content stays current.
- Plugins that exist here but were removed upstream are **not** deleted.
- If the resulting count would exceed the 2000-plugin loader limit, the sync
  aborts without committing (manual re-split needed); watch for that failure.

## Notes

- Most plugins are external URL sources (pointing at their own GitHub repos, pinned by SHA).
- Six plugins are local-directory sources and their files are bundled in this repo:
  `quickdesign`, `testdino`, `tres-finance-plugin`, `eli5`, `next-steps`, `html-plan`.
- The initial content is a static snapshot (2026-12-04); the auto-sync keeps it current.
