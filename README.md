# Jobzeta Job Search for AI assistants

<img src="assets/icon-128.png" alt="Jobzeta" width="64" height="64" align="right">

Jobzeta Job Search is a hosted [Model Context Protocol](https://modelcontextprotocol.io) server. It lets AI assistants search open jobs taken directly from employers' own career sites and hiring systems, like Workday, Greenhouse, Lever and iCIMS, instead of reposts from other job boards. Ask for roles by title, company, location, remote work, experience level or minimum salary. Read a full job description, see everything a company is hiring for, and go straight to the employer's own application page. You apply on the employer's site yourself. No account, API key or sign-in is needed.

| | |
| --- | --- |
| Server URL | `https://jobzeta.com/api/mcp` |
| Transport | Streamable HTTP (stateless, JSON responses) |
| Authentication | None |
| Protocol versions | `2026-07-28`, `2025-11-25`, `2025-06-18`, `2025-03-26` |
| Registry name | `com.jobzeta/jobzeta` |
| Inline UI | MCP Apps (`ui://jobzeta/search-results-v3.html`), plus ChatGPT's `openai/outputTemplate` |

This repository holds the client configs, plugin packages and directory listings. The server itself runs at jobzeta.com.

## Install

Use **Jobzeta Job Search** (or `jobzeta` where a short name is required) and the URL `https://jobzeta.com/api/mcp`. Choose **No authentication** wherever you're asked.

### Claude (web, desktop and mobile)

Open [Settings → Connectors](https://claude.ai/customize/connectors) and choose **Add custom connector**. Paste the URL, leave the OAuth fields empty and select **Add**. In a chat, turn Jobzeta on under **+ → Connectors**. On Team and Enterprise plans an owner adds it in **Organization settings → Connectors** first.

### Claude Code

```sh
claude mcp add --transport http jobzeta https://jobzeta.com/api/mcp
```

Or install it as a plugin from this repo:

```sh
claude plugin marketplace add grecoman/jobzeta-mcp
claude plugin install jobzeta@jobzeta
```

### ChatGPT

Open **Plugins → + → Add custom MCP server**. Enter the name and URL, choose **No authentication**, then create and install the plugin. Mention it with `@Jobzeta` in a chat.

### Codex

```sh
codex mcp add jobzeta --url https://jobzeta.com/api/mcp
```

Or add it to `~/.codex/config.toml`:

```toml
[mcp_servers.jobzeta]
url = "https://jobzeta.com/api/mcp"
```

### Cursor / Grok Build

[Add to Cursor](https://cursor.com/en/install-mcp?name=jobzeta&config=eyJ1cmwiOiJodHRwczovL2pvYnpldGEuY29tL2FwaS9tY3AifQ%3D%3D), or paste this deeplink into your browser:

```text
cursor://anysphere.cursor-deeplink/mcp/install?name=jobzeta&config=eyJ1cmwiOiJodHRwczovL2pvYnpldGEuY29tL2FwaS9tY3AifQ%3D%3D
```

Or add it to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{ "mcpServers": { "jobzeta": { "url": "https://jobzeta.com/api/mcp" } } }
```

### VS Code and GitHub Copilot

[Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522jobzeta%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fjobzeta.com%252Fapi%252Fmcp%2522%257D) · [Install in VS Code Insiders](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522jobzeta%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fjobzeta.com%252Fapi%252Fmcp%2522%257D)

```sh
code --add-mcp '{"name":"jobzeta","type":"http","url":"https://jobzeta.com/api/mcp"}'
```

Or add it to `.vscode/mcp.json`:

```json
{ "servers": { "jobzeta": { "type": "http", "url": "https://jobzeta.com/api/mcp" } } }
```

For the Copilot CLI and harness, use `~/.copilot/mcp-config.json`:

```json
{ "mcpServers": { "jobzeta": { "type": "http", "url": "https://jobzeta.com/api/mcp", "tools": ["*"] } } }
```

### Gemini CLI

```sh
gemini extensions install https://github.com/grecoman/jobzeta-mcp
```

Or add it to `~/.gemini/settings.json`:

```json
{ "mcpServers": { "jobzeta": { "httpUrl": "https://jobzeta.com/api/mcp" } } }
```

### Antigravity

```sh
agy mcp add --type http jobzeta https://jobzeta.com/api/mcp
```

Or add it to `~/.gemini/config/mcp_config.json`:

```json
{ "mcpServers": { "jobzeta": { "serverUrl": "https://jobzeta.com/api/mcp" } } }
```

### Windsurf / Devin

Add it to `~/.config/devin/mcp_config.json` (Windows: `%AppData%\devin\mcp_config.json`; older installs use `~/.codeium/windsurf/mcp_config.json`):

```json
{ "mcpServers": { "jobzeta": { "serverUrl": "https://jobzeta.com/api/mcp" } } }
```

### Zed

Add it to `settings.json`:

```json
{ "context_servers": { "jobzeta": { "url": "https://jobzeta.com/api/mcp" } } }
```

### JetBrains AI Assistant

Open **Settings → Tools → AI Assistant → Model Context Protocol → Add**, choose JSON and paste:

```json
{ "mcpServers": { "jobzeta": { "url": "https://jobzeta.com/api/mcp" } } }
```

### Goose

Open this link, or add the server to `~/.config/goose/config.yaml`:

```text
goose://extension?url=https%3A%2F%2Fjobzeta.com%2Fapi%2Fmcp&type=streamable_http&id=jobzeta&name=Jobzeta%20Job%20Search&description=Search%20open%20jobs%20from%20employers%27%20own%20career%20sites
```

```yaml
extensions:
  jobzeta:
    name: Jobzeta Job Search
    type: streamable_http
    uri: https://jobzeta.com/api/mcp
    enabled: true
    timeout: 300
```

### LM Studio

Add it to `~/.lmstudio/mcp.json`, or open `lmstudio://add_mcp?name=jobzeta&config=eyJ1cmwiOiJodHRwczovL2pvYnpldGEuY29tL2FwaS9tY3AifQ%3D%3D`:

```json
{ "mcpServers": { "jobzeta": { "url": "https://jobzeta.com/api/mcp" } } }
```

### Continue

Save as `.continue/mcpServers/jobzeta.yaml`:

```yaml
name: Jobzeta Job Search
version: 1.3.0
schema: v1
mcpServers:
  - name: jobzeta
    type: streamable-http
    url: https://jobzeta.com/api/mcp
```

### Cline

Open **MCP Servers → Remote Servers**, name it `jobzeta` and paste the URL. Cline can also set it up from [llms-install.md](llms-install.md).

### Grok

Open [grok.com/connectors](https://grok.com/connectors), choose **New Connector → Custom**, enter the name and URL and leave authentication empty.

### Mistral Le Chat

Open **Connectors → + Add Connector → Custom MCP Connector**. Name it `jobzeta`, paste the URL and choose **No authentication**.

### Perplexity

Open **Plugins → Add custom → Add MCP connector → Remote**. Paste the URL, then under **Advanced** choose authentication **None** and transport **Streamable HTTP**.

### Microsoft Copilot Studio

In an agent, open **Tools → Add a tool → New tool → Model Context Protocol**. Enter the name, a description and the URL, and choose authentication **None**.

### Docker MCP Toolkit

The [catalog entry](registry/docker/jobzeta) points at the hosted server. Until it's in Docker's catalog, import it locally from a checkout of [docker/mcp-registry](https://github.com/docker/mcp-registry).

### Clients that only run local (stdio) servers

Bridge to the hosted server with [`mcp-remote`](https://www.npmjs.com/package/mcp-remote):

```json
{
  "mcpServers": {
    "jobzeta": { "command": "npx", "args": ["-y", "mcp-remote@0.18.3", "https://jobzeta.com/api/mcp"] }
  }
}
```

This works for `claude_desktop_config.json` and any other client that only launches commands.

## Tools

| Tool | What it does | Effect |
| --- | --- | --- |
| `search_jobs` | Search open jobs by title words, company, location, country, US state, remote, experience level, minimum posted salary and posting age. Similar postings are grouped. | Read only |
| `company_jobs` | Everything a company has posted in the last 60 days, newest first. | Read only |
| `get_job` | One job's full description, department, employment type, pay and apply link. | Read only |
| `match_jobs` | Rank open jobs by similarity to a pasted resume or profile. Listed when profile matching is enabled. The text is used only for the ranking and isn't stored. | Read only |
| `create_alert` | Send a confirmation email for a job alert, only when the user asks and gives their own address. Nothing is activated until they confirm. Listed when enabled. | Sends one email |

Every job includes `url` (its public Jobzeta page) and `apply_url` (the employer's own posting). Prompts: `find_jobs`, `whats_new_at_company`, `compare_roles` and `find_jobs_for_resume`.

## Try it

- "Find remote product designer jobs posted in the last week and link me to the employer's application."
- "What is Stripe hiring for right now?"
- "Show software engineering jobs in Austin whose salary range reaches $150,000 a year."
- "Read the first job's description and tell me which qualifications I'd need to work on."

## Check the server yourself

```sh
npx @modelcontextprotocol/inspector --cli https://jobzeta.com/api/mcp --transport http --method tools/list
npx @modelcontextprotocol/inspector --cli https://jobzeta.com/api/mcp --transport http --method tools/call --tool-name search_jobs --tool-arg query=nurse --tool-arg limit=3
```

[docs/test-cases.md](docs/test-cases.md) has the full reviewer test run.

## Privacy and limits

Jobzeta logs each call's tool name, its search terms and filters (job title, company, location, remote, pay and experience filters, and the id of a job looked up), the number of results, the duration, the AI app's name, and the country, region and language reported by Jobzeta's network provider. To group one person's calls, it also stores a daily code: a keyed one-way hash of the IP address and the date, which can't be turned back into the address. It never stores profile text sent to `match_jobs` (only its length), email addresses from `create_alert`, or IP addresses, which it uses only briefly, in memory, for rate limits. Logs are kept for up to 400 days. Each address can make 60 calls a minute and 1,000 a day. Read the full [privacy policy](https://jobzeta.com/privacy) and [terms](https://jobzeta.com/terms).

## Support

Visit the [Jobzeta help center](https://jobzeta.com/help) or email help@jobzeta.com. Open an [issue](https://github.com/grecoman/jobzeta-mcp/issues) for problems with a client config in this repo.

Published by Avaronik LLC. The files in this repository are under the [MIT license](LICENSE). The Jobzeta name and logo are trademarks of Avaronik LLC.
