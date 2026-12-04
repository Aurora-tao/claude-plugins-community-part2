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

## Notes

- Most plugins are external URL sources (pointing at their own GitHub repos, pinned by SHA).
- Six plugins are local-directory sources and their files are bundled in this repo:
  `quickdesign`, `testdino`, `tres-finance-plugin`, `eli5`, `next-steps`, `html-plan`.
- This is a static snapshot (2026-12-04). Upstream is synced nightly; re-split from
  upstream if you need current entries.
