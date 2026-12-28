from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints

CustomerId = Annotated[
    str,
    Field(pattern=r"^CUST-\d{5}$", description="A customer ID with format CUST-XXXXX."),
]

CustomerName = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]

PositiveAmount = Annotated[
    float, Field(gt=0, description="A positive floating point quantity.")
]

NonNegativeAmount = Annotated[
    float, Field(ge=0, description="A non-negative floating point quantity.")
]

RefundReason = Annotated[
    str,
    Field(
        min_length=10,
        description="A reason for a refund; must be at least 10 characters long.",
    ),
]

RefundStatus = Literal["Processed", "Failed"]


class CustomerRecord(BaseModel):
    customer_id: CustomerId
    name: CustomerName
    balance: NonNegativeAmount


class RefundRecord(BaseModel):
    customer_id: CustomerId
    amount: PositiveAmount
    reason: RefundReason
    status: RefundStatus
