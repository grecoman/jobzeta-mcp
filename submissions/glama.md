# Glama

Glama imports Streamable HTTP servers from the official MCP Registry every hour, so publish there first ([mcp-registry.md](mcp-registry.md)). The listing then appears under https://glama.ai/mcp/connectors.

**If it hasn't appeared after a day:** Connectors → **Add Server** → **Hosted endpoint**. Name: Jobzeta Job Search. Description: the registry description. URL: `https://jobzeta.com/api/mcp`. Try it in the Glama Inspector first.

**Claim it** (claimed connectors rank higher): choose Claim on the listing. Then either add the TXT record Glama shows at `_glama-claim.jobzeta.com`, or set `GLAMA_CLAIM_JSON` on the Render web service to the JSON Glama shows. The app serves that at `https://jobzeta.com/.well-known/glama.json`. Then select **Check**.

In the connector's **Admin → Test profile**, set auth to None so Glama's hourly health check and tool-quality score work.

Note the connector page URL (`https://glama.ai/mcp/connectors/com.jobzeta/<slug>`): the awesome list needs it.
