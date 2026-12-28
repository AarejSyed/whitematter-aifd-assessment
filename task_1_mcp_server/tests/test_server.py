import json
import subprocess
import sys


def _send_rpc(proc: subprocess.Popen, payload: dict) -> dict:
    proc.stdin.write(json.dumps(payload) + "\n")
    proc.stdin.flush()
    line = proc.stdout.readline()
    assert line, "Server closed stdout unexpectedly"
    # Verify stdout emits strictly valid JSON-RPC (no stray print/log output)
    return json.loads(line)


def test_stdio_isolation_and_protocol_compliance():
    proc = subprocess.Popen(
        [sys.executable, "-m", "task_1_mcp_server.server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        # 1. MCP Initialize handshake
        init_res = _send_rpc(
            proc,
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "pytest-client", "version": "0.1.0"},
                },
            },
        )
        assert "result" in init_res

        # Send initialized notification (no response expected)
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        proc.stdin.flush()

        # 2. List tools
        list_res = _send_rpc(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        tool_names = {t["name"] for t in list_res["result"]["tools"]}
        assert tool_names == {"get_customer_record", "trigger_refund"}

        # 3. Valid get_customer_record
        valid_cust = _send_rpc(
            proc,
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "get_customer_record", "arguments": {"customer_id": "CUST-00001"}},
            },
        )
        assert not valid_cust["result"].get("isError", False)
        assert "Alice Smith" in json.dumps(valid_cust["result"])

        # 4. Invalid customer_id format (including CUST-00000) -> rejected
        bad_id = _send_rpc(
            proc,
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "get_customer_record", "arguments": {"customer_id": "CUST-00000"}},
            },
        )
        assert "error" in bad_id or bad_id["result"].get("isError") is True

        # 5. Valid trigger_refund
        valid_refund = _send_rpc(
            proc,
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {
                    "name": "trigger_refund",
                    "arguments": {
                        "customer_id": "CUST-00002",
                        "amount": 25.50,
                        "reason": "Duplicate billing charge on invoice",
                    },
                },
            },
        )
        assert not valid_refund["result"].get("isError", False)
        assert "Processed" in json.dumps(valid_refund["result"])

        # 6. Invalid trigger_refund (negative amount & short/whitespace reason) -> rejected
        bad_refund = _send_rpc(
            proc,
            {
                "jsonrpc": "2.0",
                "id": 6,
                "method": "tools/call",
                "params": {
                    "name": "trigger_refund",
                    "arguments": {
                        "customer_id": "CUST-00002",
                        "amount": -10.0,
                        "reason": "   short  ",
                    },
                },
            },
        )
        assert "error" in bad_refund or bad_refund["result"].get("isError") is True
    finally:
        proc.terminate()
        proc.wait(timeout=5)
