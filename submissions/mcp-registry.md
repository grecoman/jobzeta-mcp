# Official MCP Registry

Publishes [server.json](../server.json) as `com.jobzeta/jobzeta`. Glama imports it hourly, PulseMCP will import it when submissions reopen, VS Code can install it by name (`vscode:mcp/by-name/com.jobzeta/jobzeta`), and Zed plans to use it as its directory.

## 1. Prove you own jobzeta.com (once)

Run this on any machine with OpenSSL 3. Keep `key.pem` private and out of git; the repo's `.gitignore` already excludes it.

```sh
openssl genpkey -algorithm Ed25519 -out key.pem
echo "jobzeta.com. IN TXT \"v=MCPv1; k=ed25519; p=$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)\""
```

Add the printed TXT record at the **apex** of jobzeta.com (host `@`) at your DNS provider. Remove any older `v=MCPv1` record.

If DNS is awkward, use HTTP instead: set `MCP_REGISTRY_AUTH` on the Render web service to the quoted value (`v=MCPv1; k=ed25519; p=…`) and use `login http` below. The app serves it at `https://jobzeta.com/.well-known/mcp-registry-auth`.

## 2. Publish

Download `mcp-publisher` from https://github.com/modelcontextprotocol/registry/releases (Windows: `mcp-publisher_windows_amd64.tar.gz`). From this repo's root:

```sh
export MCP_PRIVATE_KEY="$(openssl pkey -in key.pem -noout -text | sed -n '/priv:/,/pub:/p' | sed '1d;$d' | tr -d ' :\n')"
mcp-publisher login dns --domain jobzeta.com      # or: login http --domain jobzeta.com
mcp-publisher validate
mcp-publisher publish
curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=com.jobzeta"
```

## Rules to remember

- Every publish needs a new version. Bump `version` in server.json **and** every manifest (build.py checks they match), and keep it equal to the server's `serverInfo.version`.
- `description` is at most 100 characters; `title` at most 100.
- Only `streamable-http` remotes; no packages.
