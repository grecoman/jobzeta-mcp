# Installing Jobzeta Job Search

Jobzeta Job Search is a hosted remote MCP server. There is nothing to download, build or run locally, and it needs no API key or account.

- Server name: `jobzeta`
- URL: `https://jobzeta.com/api/mcp`
- Transport: Streamable HTTP
- Authentication: none

## Cline

Add this entry to `cline_mcp_settings.json` (keep any servers already there):

```json
{
  "mcpServers": {
    "jobzeta": {
      "type": "streamableHttp",
      "url": "https://jobzeta.com/api/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

## Check that it works

Call the `search_jobs` tool with `{"query": "software engineer", "limit": 3}`. A working install returns a list of open jobs, each with a `url` and an `apply_url`. Then call `get_job` with one returned `id` to see the full posting.

If the client can only start local commands, use the bridge instead:

```json
{ "mcpServers": { "jobzeta": { "command": "npx", "args": ["-y", "mcp-remote@0.18.3", "https://jobzeta.com/api/mcp"] } } }
```
