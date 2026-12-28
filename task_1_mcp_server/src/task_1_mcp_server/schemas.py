from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints

# Data types with custom restrictions

CustomerId = Annotated[
    int,
    Field(
        gt=0,
        le=99999,
        description="Unique customer record ID; must be a positive integer of five digits or less."
    )
]

CustomerIdString = Annotated[
    str,
    Field(
        pattern=r"^CUST-(?:0000[1-9]|000[1-9]\d|00[1-9]\d{2}|0[1-9]\d{3}|[1-9]\d{4})$",
        description="Unique customer ID string of format CUST-XXXXX (CUST-00001 to CUST-99999).",
    ),
]

CustomerName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        strip_whitespace=True
    ),
    Field(
        description="Non-empty string representing a customer's name."
    )
]

PositiveAmount = Annotated[
    float,
    Field(
        gt=0,
        description="Positive floating point quantity."
    )
]

NonNegativeAmount = Annotated[
    float,
    Field(
        ge=0,
        description="Non-negative floating point quantity."
    )
]

RefundId = Annotated[
    int,
    Field(
        gt=0,
        description="Unique refund record ID."
    )
]

RefundReason = Annotated[
    str,
    StringConstraints(
        min_length=10,
        strip_whitespace=True
    ),
    Field(
        description="Reason for a refund; must be at least 10 characters long.",
    )
]

RefundStatus = Annotated[
    Literal["Processed", "Failed"],
    Field(
        description="Status of a refund request; must be either 'Processed' or 'Failed'."
    )
]


# Helper methods

def raw_customer_id_to_string(raw_customer_id: CustomerId) -> CustomerIdString:
    """Convert a CustomerId to a string representation."""
    
    return f"CUST-{raw_customer_id:05d}"


def string_to_raw_customer_id(customer_id_str: CustomerIdString) -> CustomerId:
    """Convert a string representation of a customer ID back to a CustomerId."""
    
    return int(customer_id_str.split("-")[1])


# Database record models

class CustomerRecord(BaseModel):
    id: CustomerId
    name: CustomerName
    balance: NonNegativeAmount


class RefundRecord(BaseModel):
    id: RefundId
    customer: CustomerRecord
    amount: PositiveAmount
    reason: RefundReason
    status: RefundStatus


# MCP tool response models

class CustomerResponse(BaseModel):
    id: CustomerIdString
    name: CustomerName
    balance: NonNegativeAmount


class RefundResponse(BaseModel):
    customer_id: CustomerIdString
    amount: PositiveAmount
    reason: RefundReason
    status: RefundStatus
