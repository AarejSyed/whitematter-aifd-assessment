from mcp.server import MCPServer

from task_1_mcp_server.src.task_1_mcp_server.schemas import (
    CustomerId,
    CustomerRecord,
    PositiveAmount,
    RefundReason,
    RefundRecord,
)

mcp = MCPServer("Task 1 MCP Server")


@mcp.tool()
def get_customer_record(customer_id: CustomerId) -> CustomerRecord:
    """Retrieve a customer record by ID."""
    # Placeholder implementation
    return CustomerRecord(customer_id=customer_id, name="John Doe", balance=51.0)


@mcp.tool()
def trigger_refund(
    customer_id: CustomerId, amount: PositiveAmount, reason: RefundReason
) -> RefundRecord:
    """Trigger a refund for a customer."""
    # Placeholder implementation
    return RefundRecord(
        customer_id=customer_id,
        amount=amount,
        reason=reason,
        status="Processed"
    )
