from task_1_mcp_server.database import customer_database, refund_database
from task_1_mcp_server.schemas import (
    CustomerId,
    CustomerRecord,
    PositiveAmount,
    RefundReason,
    RefundRecord,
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


def get_customer_record_by_id(customer_id: CustomerId) -> CustomerRecord:
    """Retrieve a customer record by ID."""
    
    # Retrieve customer record from the mock database
    customer = customer_database.get(customer_id)

    # If the customer is not found, raise an error
    if customer is None:
        raise ValueError(f"Customer with ID {customer_id} not found.")
    
    return customer
