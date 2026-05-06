#!/usr/bin/env -S uv run --script
"""Toggl MCP server — minimal: returns the currently running time entry."""

from __future__ import annotations

import os
from datetime import datetime, timezone
from typing import Any

import httpx
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()

API_KEY = os.environ["TOGGL_API_KEY"]
BASE_URL = "https://api.track.toggl.com/api/v9"

mcp = FastMCP("toggl")


@mcp.tool()
def get_running_time_entry() -> dict[str, Any] | None:
    """Return the currently running time entry, or None if nothing is running."""
    with httpx.Client(
        auth=(API_KEY, "api_token"),
        base_url=BASE_URL,
        timeout=10.0,
    ) as c:
        r = c.get("/me/time_entries/current")
        r.raise_for_status()
        entry = r.json()

    if entry is None:
        return None

    start = datetime.fromisoformat(entry["start"].replace("Z", "+00:00"))
    elapsed = int((datetime.now(timezone.utc) - start).total_seconds())
    h, rem = divmod(elapsed, 3600)
    m, s = divmod(rem, 60)
    entry["elapsed_seconds"] = elapsed
    entry["elapsed"] = f"{h}h {m}m {s}s" if h else f"{m}m {s}s"
    return entry


if __name__ == "__main__":
    mcp.run()
