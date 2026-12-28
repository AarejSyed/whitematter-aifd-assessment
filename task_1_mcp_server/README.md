# WhiteMatter AI Field Developer Assessment: Custom MCP Server (Task 1)

A runnable Model Context Protocol (MCP) server implemented in Python using the official `mcp` SDK and Pydantic v2, communicating over `stdio` with strict input validation and `stderr`-only diagnostic logging.

## Project Structure

```text
task_1_mcp_server/
├── README.md
├── uv.lock
├── pyproject.toml
├── src/task_1_mcp_server/
│   ├── schemas.py      # Pydantic v2 domain types, regex/length constraints, & I/O models
│   ├── database.py     # In-memory mock customer and refund stores
│   ├── repository.py   # Data-access helpers & lookup validation
│   └── server.py       # MCPServer definition, tool handlers, & stdio entrypoint
└── tests/
    └── test_server.py  # Subprocess stdio integration & validation tests
```

## Setup & Running

### 1. Install Dependencies (via `uv`)
```bash
cd task_1_mcp_server
uv sync
```

### 2. Run the MCP Server (`stdio`)
```bash
uv run python -m task_1_mcp_server.server
```

### 3. Inspect Interactively (Optional)
```bash
uv run mcp dev src/task_1_mcp_server/server.py
```

### 4. Run Automated Tests
```bash
uv run pytest -v
```

## Design Highlights & Trade-offs
* **STDIO Isolation:** All diagnostic logging is routed to `stderr` so `stdout` carries only JSON-RPC 2.0 protocol messages.
* **Validation & Error Handling:** Input formats are enforced via Pydantic v2 schemas (`CUST-00001` through `CUST-99999`, positive float amounts, trimmed refund reason strings $\ge 10$ characters) so malformed inputs are rejected before hitting business logic.
* **Future Improvements:** Back the repository layer with SQLite/PostgreSQL, add idempotency keys for refund requests, and enforce refund limits against historical transaction totals.
