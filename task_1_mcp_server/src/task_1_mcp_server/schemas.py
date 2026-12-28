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
        pattern=r"^CUST-\d{5}$",
        description="Unique customer ID string of format CUST-XXXXX."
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
