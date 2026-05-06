# Toggl MCP Server

Minimal Python MCP server exposing one tool: `get_running_time_entry`,
which returns your currently running Toggl time entry (or `None`).

## Setup

1. Put your Toggl API key in `.env`:
   ```
   TOGGL_API_KEY=your_token_here
   ```
2. Install deps: `uv sync`
3. Run: `uv run mcp_server.py`

## Wire into Claude Code / Claude Desktop

Add to your MCP config:

```json
{
  "mcpServers": {
    "toggl": {
      "command": "uv",
      "args": ["--directory", "/absolute/path/to/toggl_mcp", "run", "mcp_server.py"]
    }
  }
}
```

## Notes

Toggl rate limit is ~30 requests/hour across all clients, so this server
intentionally exposes a single read-only tool.
