from database import customer_database
from mcp.server import MCPServer
from schemas import (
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
    
    # Retrieve customer record from the mock database
    raw_customer_id = string_to_raw_customer_id(customer_id)
    customer = customer_database.get(raw_customer_id)

    # If the customer is not found, raise an error
    if customer is None:
        raise ValueError(f"Customer with ID {customer_id} not found.")
    
    # Return the customer record as a CustomerResponse
    return CustomerResponse(
        id=raw_customer_id_to_string(customer.id),
        name=customer.name,
        balance=customer.balance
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


def string_to_raw_customer_id(customer_id_str: CustomerIdString) -> CustomerId:
    """Convert a string representation of a customer ID back to a CustomerId."""
    
    return int(customer_id_str.split("-")[1])
