# Awesome lists

## punkpeye/awesome-remote-mcp-servers

Remote-only servers belong in this list, not in `awesome-mcp-servers`. Prerequisites:

1. Star https://github.com/punkpeye/awesome-remote-mcp-servers. Pull requests from accounts that haven't starred it aren't merged.
2. The [Glama](glama.md) connector page exists.
3. **jobzeta.com links to the Glama connector page**, for example in the footer or on a "Use Jobzeta in your AI assistant" page. The README or the Glama page doesn't count.

Add this under `### 💼 Jobs & Careers`, in alphabetical order:

```markdown
- [Jobzeta Job Search](https://jobzeta.com) `https://jobzeta.com/api/mcp`
  [![Jobzeta Job Search MCP connector](https://glama.ai/mcp/connectors/com.jobzeta/<slug>/badges/score.svg)](https://glama.ai/mcp/connectors/com.jobzeta/<slug>)
  🔓 - Search open jobs from employers' own career sites, read full postings and get the employer's apply link.
```

Put the Glama connector URL in the pull request description. CI checks the badge and sends an `initialize` to the endpoint.
