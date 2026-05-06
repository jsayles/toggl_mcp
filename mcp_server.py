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


def _client() -> httpx.Client:
    return httpx.Client(
        auth=(API_KEY, "api_token"),
        base_url=BASE_URL,
        timeout=10.0,
    )


def _annotate_elapsed(entry: dict[str, Any]) -> dict[str, Any]:
    start = datetime.fromisoformat(entry["start"].replace("Z", "+00:00"))
    elapsed = int((datetime.now(timezone.utc) - start).total_seconds())
    h, rem = divmod(elapsed, 3600)
    m, s = divmod(rem, 60)
    entry["elapsed_seconds"] = elapsed
    entry["elapsed"] = f"{h}h {m}m {s}s" if h else f"{m}m {s}s"
    return entry


@mcp.tool()
def get_running_time_entry() -> dict[str, Any] | None:
    """Return the currently running time entry, or None if nothing is running."""
    with _client() as c:
        r = c.get("/me/time_entries/current")
        r.raise_for_status()
        entry = r.json()

    if entry is None:
        return None
    return _annotate_elapsed(entry)


@mcp.tool()
def set_running_description(description: str) -> dict[str, Any] | None:
    """Set the description on the currently running time entry.

    Re-fetches the running entry first so the update always targets whatever is
    running right now (the timer may have been stopped/started outside Claude).
    Returns the updated entry, or None if nothing is running.
    """
    with _client() as c:
        r = c.get("/me/time_entries/current")
        r.raise_for_status()
        entry = r.json()
        if entry is None:
            return None

        workspace_id = entry["workspace_id"]
        entry_id = entry["id"]
        r = c.put(
            f"/workspaces/{workspace_id}/time_entries/{entry_id}",
            json={"description": description},
        )
        r.raise_for_status()
        updated = r.json()

    return _annotate_elapsed(updated)


if __name__ == "__main__":
    mcp.run()
