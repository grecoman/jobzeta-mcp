# Grok marketplace (Grok, Grok Bot and Cursor)

**Where:** https://grok.com/marketplace/submit-a-plugin. One form lists the plugin on Grok (marked "Coming soon"), Grok Bot and **Cursor**, now Grok Build. Every submission is reviewed by hand.

| Field | Value |
| --- | --- |
| Your name / work email | the submitter's |
| Organization name | Avaronik LLC |
| Organization handle | `jobzeta` (lowercase, unique) |
| MCP server URL or public GitHub repo | `https://jobzeta.com/api/mcp` |
| Logo URL (square SVG or PNG) | `https://jobzeta.com/brand/jobzeta-icon.svg` |
| Website | `https://jobzeta.com` |
| Where to list | Cursor, Grok Bot, Grok |
| Description | Jobzeta pulls open jobs directly from employers' own career sites and hiring systems, like Workday, Greenhouse, Lever and iCIMS, instead of reposting other job boards. Search by title, company, location, remote work or minimum salary, newest postings first. Read full descriptions, see everything a company is hiring for, and apply on the employer's own site. No account needed. |

**How to test it:**

> Remote MCP server, Streamable HTTP, no authentication: https://jobzeta.com/api/mcp. Setup guide: https://github.com/grecoman/jobzeta-mcp#readme.
> 1. "Find remote data analyst jobs posted in the last 7 days" → `search_jobs` {"query":"data analyst","remote":true,"posted_within_days":7}
> 2. "What is Stripe hiring for right now?" → `company_jobs` {"company":"Stripe"}
> 3. "Read the first job's description" → `get_job` {"id":"<id from step 1>"}
> 4. "Show me more" → `search_jobs` with the same arguments plus `cursor` = the returned `next_cursor`
> Every job has `url` (Jobzeta page) and `apply_url` (employer posting). Full cases: https://github.com/grecoman/jobzeta-mcp/blob/main/docs/test-cases.md

Test in Cursor (the README's Add to Cursor link) and in Grok (grok.com/connectors → New Connector → Custom) before ticking the testing box, then accept the Publisher Terms.

## Cursor directory

At https://cursor.directory/plugins/new (also grok-build.directory), sign in and paste `https://github.com/grecoman/jobzeta-mcp`. The directory reads [.mcp.json](../.mcp.json) from the repo root and reviews it automatically.
