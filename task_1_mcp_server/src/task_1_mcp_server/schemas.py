from typing import Annotated

from pydantic import BaseModel, Field

CustomerId = Annotated[
    str,
    Field(pattern=r"^CUST-\d{5}$", description="A customer ID with format CUST-XXXXX."),
]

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

RefundStatus = Annotated[
    str,
    Field(
        regex=r"^(Processed|Failed)$",
        description="The status of a refund; must be one of 'Processed' or 'Failed'.",
    ),
]


class CustomerRecord(BaseModel):
    customer_id: CustomerId
    name: str
    balance: NonNegativeAmount


class RefundRecord(BaseModel):
    customer_id: CustomerId
    amount: PositiveAmount
    reason: RefundReason
    status: RefundStatus
