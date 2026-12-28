import logging
import sys

from mcp.server import MCPServer

from task_1_mcp_server.repository import (
    add_new_refund_record,
    get_customer_record_by_id,
)
from task_1_mcp_server.schemas import (
    CustomerIdString,
    CustomerRecord,
    CustomerResponse,
    PositiveAmount,
    RefundReason,
    RefundResponse,
    raw_customer_id_to_string,
    string_to_raw_customer_id,
)

# Set up logging and route to stderr; MCP server uses stdout for responses
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

mcp = MCPServer("Task 1 MCP Server")


@mcp.tool()
def get_customer_record(customer_id: CustomerIdString) -> CustomerResponse:
    """Retrieve a customer record by ID."""

    logger.info(f"Retrieving customer record for ID {customer_id}")
    
    # Retrieve customer record from the mock database
    customer = get_customer_record_by_string_id(customer_id)
    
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

    logger.info(f"Triggering refund for customer ID {customer_id} with amount {amount} and reason '{reason}'")
    
    # Retrieve customer record from the mock database
    customer = get_customer_record_by_string_id(customer_id)

    # Register refund in the mock database
    refund = add_new_refund_record(customer, amount, reason)
        
    # Return the refund record as a RefundResponse
    return RefundResponse(
        customer_id=raw_customer_id_to_string(refund.customer.id),
        amount=refund.amount,
        reason=refund.reason,
        status=refund.status
    )


def get_customer_record_by_string_id(customer_id_str: CustomerIdString) -> CustomerRecord:
    """Retrieve a customer record by string ID."""
    
    # Convert string ID to raw CustomerId
    customer_id = string_to_raw_customer_id(customer_id_str)
    
    # Retrieve customer record from the mock database
    return get_customer_record_by_id(customer_id)


if __name__ == "__main__":
    # Start the MCP server and use stdio transport
    logger.info("Starting Task 1 MCP Server...")
    mcp.run(transport="stdio")
