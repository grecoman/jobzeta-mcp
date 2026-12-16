# Claude plugin directory (Claude Code and Cowork)

**Where:** https://claude.ai/directory/manage → **Submit new** → **Plugin bundle**. The account needs GitHub connected with push access to `grecoman/jobzeta-mcp`, and the repo must be public to publish.
**Docs:** https://claude.com/docs/plugins/submit · checklist: https://claude.com/docs/plugins/pre-submission-checklist

The `anthropics/claude-plugins-official` repo doesn't take outside pull requests. Use the portal.

## What's in the bundle

- [.claude-plugin/plugin.json](../.claude-plugin/plugin.json): name, version, description, author, license, icon and the four directory URLs
- [.mcp.json](../.mcp.json): `{"type": "http", "url": "https://jobzeta.com/api/mcp"}`
- [skills/jobzeta-job-search/SKILL.md](../skills/jobzeta-job-search/SKILL.md): how to search well and show both links
- [.claude-plugin/marketplace.json](../.claude-plugin/marketplace.json): makes the repo itself a marketplace (`claude plugin marketplace add grecoman/jobzeta-mcp`)

The bundle meets the limits: README over 40 words, MIT `LICENSE`, every file under 256 KiB, under 512 files, no system files, no unpinned packages.

## Steps

1. **Source:** repository `grecoman/jobzeta-mcp`, plugin path empty (repo root), branch `main` → **Validate**. Run `claude plugin validate --strict .` locally first.
2. **Listing details:** read from plugin.json and the README; check them.
3. **Data handling:** same answers as the [connector](anthropic-connector.md#7-data-handling).
4. **Compliance:** contact email help@jobzeta.com and the four acknowledgments.
5. **Review and submit:** choose the GitHub push webhook so new versions are picked up. Leave auto-publish off until the first review passes.

At most 10 submissions per organization per 24 hours. For questions, email directory@anthropic.com.
