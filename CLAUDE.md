# Toggl MCP Server

Minimal MCP server exposing Toggl Track. Currently one tool:
`get_running_time_entry` — returns the currently running time entry, or `None`.

## Stack
- Python 3.14+, `uv`
- `mcp[cli]`, `httpx` (sync), `python-dotenv`

## Toggl API
- Base: `https://api.track.toggl.com/api/v9`
- Auth: HTTP Basic — username = API token, password = literal `api_token`
- Endpoint used: `GET /me/time_entries/current`
- Docs: https://djigor.github.io/toggl-api-v9/

## Config
- API key in `.env` as `TOGGL_API_KEY` (loaded via `python-dotenv`).
- Toggl rate limit: ~30 requests/hour across all clients — keep tool calls sparing.

## Run
- Dev: `uv run mcp_server.py`
