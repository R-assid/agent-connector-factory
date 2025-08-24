# Agent & Connector Factory (LangChain + OpenAI + Microsoft 365)

Spin up new agents/connectors quickly. Includes MCP scaffold, Graph/SharePoint connector stubs, prompt tests, and CI pipeline.

## Modules
- `agents/` – example agent (HUEY-style) with tools
- `connectors/` – Microsoft Graph/SharePoint stubs
- `mcp/` – Model Context Protocol manifest + handler
- `configs/` – YAML-driven agent config
- `src/server.py` – FastAPI bridge for HTTP/webhook usage

## Quickstart
1. **Secrets** (environment or Key Vault):
   - `OPENAI_API_KEY` (Enterprise)
   - `MSFT_CLIENT_ID`, `MSFT_TENANT_ID`
   - `MSFT_CLIENT_SECRET` *(or use OIDC + Managed Identity)*
   - `GRAPH_SCOPES` (e.g., `Files.ReadWrite.All, Sites.Read.All`)

2. **Dev**
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.server:app --reload --port 8080
```

3. **Create a new agent**
- Duplicate `agents/sample_agent/` and update `configs/agent.yaml`.

4. **CI**
- On PR: tests + prompt-evals + security scan
- On main: build + push image + optional deploy

## Export to Copilot Studio / Teams
- Use `src/server.py` public HTTPS endpoint as an OAuth-protected connector.
- Or package as a Teams app with Bot Framework registration.

## Observability
- Add `APPINSIGHTS_CONNECTION_STRING` for logging/metrics.
