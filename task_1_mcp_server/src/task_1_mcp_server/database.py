from task_1_mcp_server.schemas import CustomerRecord, RefundRecord

# Simplified mock database of customer records
customer_database: dict[int, CustomerRecord] = {
    1: CustomerRecord(id=1, name="Alice Smith", balance=100.0),
    2: CustomerRecord(id=2, name="Bob Johnson", balance=50.0),
    3: CustomerRecord(id=3, name="Charlie Brown", balance=75.0),
    4: CustomerRecord(id=4, name="Diana Prince", balance=200.0),
    5: CustomerRecord(id=5, name="Ethan Hunt", balance=150.0),
}

# Simplified mock database of refund records
refund_database: dict[int, RefundRecord] = {}
