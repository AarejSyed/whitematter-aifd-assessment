from mcp.server import MCPServer

from task_1_mcp_server.src.task_1_mcp_server.schemas import (
    CustomerId,
    CustomerIdString,
    CustomerResponse,
    PositiveAmount,
    RefundReason,
    RefundResponse,
)

mcp = MCPServer("Task 1 MCP Server")


@mcp.tool()
def get_customer_record(customer_id: CustomerIdString) -> CustomerResponse:
    """Retrieve a customer record by ID."""
    
    # Placeholder implementation
    return CustomerResponse(
        id=customer_id,
        name="John Doe",
        balance=51.0
    )


@mcp.tool()
def trigger_refund(
    customer_id: CustomerIdString,
    amount: PositiveAmount,
    reason: RefundReason
) -> RefundResponse:
    """Trigger a refund for a customer."""
    
    # Placeholder implementation
    return RefundResponse(
        customer_id=customer_id,
        amount=amount,
        reason=reason,
        status="Processed"
    )


def raw_customer_id_to_string(raw_customer_id: CustomerId) -> CustomerIdString:
    """Convert a CustomerId to a string representation."""
    
    return f"CUST-{raw_customer_id:05d}"
