# WhiteMatter AI Field Developer Assessment

Repository containing my submission for the WhiteMatter AI Field Developer (AIFD) technical assessment.

## Completed Task

* **[Task 1: Custom MCP Server (`./task_1_mcp_server`)](./task_1_mcp_server):** A runnable Model Context Protocol (MCP) server built with the official Python `mcp` SDK and Pydantic v2 over `stdio`, featuring strict input validation (`get_customer_record`, `trigger_refund`), `stderr`-only diagnostic logging, and an automated `pytest` stdio integration suite.

## Quickstart

```bash
cd task_1_mcp_server
uv sync
uv run pytest -v
```

See [`task_1_mcp_server/README.md`](./task_1_mcp_server/README.md) for full setup, interactive inspection, and design notes.
