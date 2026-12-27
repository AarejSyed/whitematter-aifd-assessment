from mcp.server import MCPServer

from task_1_mcp_server.src.task_1_mcp_server.schemas import (
    CustomerId,
    PositiveAmount,
    RefundReason,
)

mcp = MCPServer("Task 1 MCP Server")


@mcp.tool()
def get_customer_record(customer_id: CustomerId) -> dict:
    """Retrieve a customer record by ID."""
    # Placeholder implementation
    return {"customer_id": customer_id, "name": "John Doe", "balance": 51.0}


@mcp.tool()
def trigger_refund(
    customer_id: CustomerId, amount: PositiveAmount, reason: RefundReason
) -> dict:
    """Trigger a refund for a customer."""
    # Placeholder implementation
    return {
        "customer_id": customer_id,
        "amount": amount,
        "reason": reason,
        "status": "Processed",
    }
