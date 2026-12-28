from database import customer_database, refund_database
from mcp.server import MCPServer
from schemas import (
    CustomerId,
    CustomerIdString,
    CustomerRecord,
    CustomerResponse,
    PositiveAmount,
    RefundReason,
    RefundRecord,
    RefundResponse,
)

mcp = MCPServer("Task 1 MCP Server")


@mcp.tool()
def get_customer_record(customer_id: CustomerIdString) -> CustomerResponse:
    """Retrieve a customer record by ID."""
    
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


def add_new_refund_record(customer: CustomerRecord, amount: PositiveAmount, reason: RefundReason) -> RefundRecord:
    """Add a new refund record to the mock database."""
    
    # Generate a new refund ID
    new_refund_id = len(refund_database) + 1
    
    # Create a new RefundRecord
    new_refund_record = RefundRecord(
        id=new_refund_id,
        customer=customer,
        amount=amount,
        reason=reason,
        status="Processed"
    )
    
    # Add the new refund record to the mock database
    refund_database[new_refund_id] = new_refund_record
    
    return new_refund_record


def get_customer_record_by_string_id(customer_id_str: CustomerIdString) -> CustomerRecord:
    """Retrieve a customer record by string ID."""
    
    # Convert string ID to raw CustomerId
    customer_id = string_to_raw_customer_id(customer_id_str)
    
    # Retrieve customer record from the mock database
    return get_customer_record_by_id(customer_id)


def get_customer_record_by_id(customer_id: CustomerId) -> CustomerRecord:
    """Retrieve a customer record by ID."""
    
    # Retrieve customer record from the mock database
    customer = customer_database.get(customer_id)

    # If the customer is not found, raise an error
    if customer is None:
        raise ValueError(f"Customer with ID {customer_id} not found.")
    
    return customer


def raw_customer_id_to_string(raw_customer_id: CustomerId) -> CustomerIdString:
    """Convert a CustomerId to a string representation."""
    
    return f"CUST-{raw_customer_id:05d}"


def string_to_raw_customer_id(customer_id_str: CustomerIdString) -> CustomerId:
    """Convert a string representation of a customer ID back to a CustomerId."""
    
    return int(customer_id_str.split("-")[1])
