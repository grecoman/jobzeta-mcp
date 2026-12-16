# Docker MCP Catalog

Docker's catalog accepts remote servers through pull requests to https://github.com/docker/mcp-registry. Every PR is reviewed by the Docker team, there is a large backlog and few servers are merged, so do this last.

1. Fork `docker/mcp-registry` and copy [registry/docker/jobzeta](../registry/docker/jobzeta) to `servers/jobzeta/`. It contains `server.yaml` (type `remote`, `streamable-http`, no OAuth), `tools.json` (`[]`) and `readme.md` (a docs link).
2. Test locally (needs Go 1.24+, Task and Docker Desktop):

   ```sh
   task catalog -- jobzeta
   docker mcp catalog import $PWD/catalogs/jobzeta/catalog.yaml
   docker mcp server enable jobzeta
   docker mcp gateway run
   ```

3. Open the pull request titled `Add Jobzeta Job Search (remote)`.
