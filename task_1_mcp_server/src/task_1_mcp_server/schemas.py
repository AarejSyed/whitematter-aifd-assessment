from typing import Annotated

from pydantic import Field

CustomerId = Annotated[
    str,
    Field(
        pattern=r"^CUST-\d{5}$",
        description="A customer ID with format CUST-XXXXX"
    )
]

PositiveAmount = Annotated[
    float,
    Field(
        gt=0,
        description="A positive floating point quantity"
    )
]

RefundReason = Annotated[
    str,
    Field(
        min_length=10,
        description="A reason for a refund; must be at least 10 characters long"
    )
]
