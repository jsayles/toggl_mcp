#!/usr/bin/env -S uv run --script
"""Toggl MCP server — minimal: returns the currently running time entry."""

from __future__ import annotations

import os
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
        return r.json()


if __name__ == "__main__":
    mcp.run()
