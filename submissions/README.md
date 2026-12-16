# Submission packages

One file per directory, with every field's value ready to paste. A person submits each one: nothing here submits automatically. Run `python scripts/build.py --live --release` first; it checks every limit below against the files and the live server.

## Before any submission

1. **Deploy the server changes** from the `mcp/marketplace-submissions` branch of the app (output schemas, 2026-07-28 support, open HTTPS origins, `/.well-known` ownership files). `build.py --live` fails until they're live.
2. **Make this repo public** at `github.com/grecoman/jobzeta-mcp`. Claude's plugin directory, Codex, Gemini, Cline, Glama, Cursor's directory and the awesome lists all need a public repo.
3. **Resolve the widget upsell.** The job cards' main button is "Tailor & apply · Pro", and there is no direct Apply button. OpenAI rejects upsell or checkout links inside a plugin, and Claude reviewers may flag it. See [openai.md](openai.md#blocker-widget-upsell).
4. **Record a demo video** (2–3 minutes, unlisted YouTube or Loom). It should show searching, a company's jobs, job details and Show more in ChatGPT and in Claude. Put its URL in `openai/plugin.json` as `demo_recording_url`.

## Order and status

| # | Directory | Package | Effort | Notes |
| --- | --- | --- | --- | --- |
| 1 | Official MCP Registry | [mcp-registry.md](mcp-registry.md) | 15 min | DNS TXT record + `mcp-publisher`. Feeds Glama, PulseMCP, VS Code and Zed. |
| 2 | Claude Connectors Directory | [anthropic-connector.md](anthropic-connector.md) | 30 min | claude.ai/directory/manage → MCP connector |
| 3 | Claude plugin directory | [anthropic-plugin.md](anthropic-plugin.md) | 10 min | Same portal → Plugin bundle, from this repo |
| 4 | OpenAI (ChatGPT + Codex) | [openai.md](openai.md) | 45 min | Upload `dist/jobzeta-openai-plugin-<version>.zip` |
| 5 | Grok marketplace (Grok, Grok Bot, Cursor) | [grok-cursor.md](grok-cursor.md) | 10 min | One form covers Cursor too |
| 6 | Cursor / Grok Build directory | [grok-cursor.md](grok-cursor.md#cursor-directory) | 5 min | Paste the repo URL |
| 7 | Glama | [glama.md](glama.md) | 10 min | Auto-imported from the registry; claim it |
| 8 | awesome-remote-mcp-servers | [awesome-lists.md](awesome-lists.md) | 10 min | Needs the Glama listing and a backlink on jobzeta.com |
| 9 | mcp.so, mcpservers.org | [other-directories.md](other-directories.md) | 10 min | Web forms |
| 10 | Cline MCP Marketplace | [cline.md](cline.md) | 5 min | GitHub issue |
| 11 | Gemini CLI extension gallery | [gemini.md](gemini.md) | 2 min | Add a repo topic |
| 12 | Perplexity | [other-directories.md](other-directories.md#perplexity) | 10 min | Connector proposal form |
| 13 | GitHub MCP Registry | [other-directories.md](other-directories.md#github-mcp-registry) | 5 min | Email after step 1 |
| 14 | Docker MCP Catalog | [docker.md](docker.md) | 30 min | PR; merges are rare |

**Not available right now:** Smithery (closed to new servers since 2026-10-31), PulseMCP (submissions paused; it will import from the registry), MCPB desktop extensions (Claude's directory no longer accepts them), Mistral Le Chat (curated, no public form). Microsoft's MCP certification lists only OAuth-based auth methods, so a no-auth server probably isn't eligible. Users can still add Jobzeta by URL in all of these (see the main README).

## Shared facts

| Field | Value |
| --- | --- |
| Name | Jobzeta Job Search |
| Publisher | Avaronik LLC |
| Website | https://jobzeta.com |
| Server URL | https://jobzeta.com/api/mcp |
| Transport / auth | Streamable HTTP / none |
| Documentation | https://github.com/grecoman/jobzeta-mcp#readme |
| Support | https://jobzeta.com/help · help@jobzeta.com |
| Privacy | https://jobzeta.com/privacy (has an "AI assistants" section) |
| Terms | https://jobzeta.com/terms |
| Square logo | `assets/icon-512.png` (PNG), `assets/icon-400.png` (Cline), https://jobzeta.com/brand/jobzeta-icon.svg (URL fields) |
| Screenshots | `assets/carousel/*.png` (1384px wide) |
| Reviewer tests | [docs/test-cases.md](../docs/test-cases.md) |
