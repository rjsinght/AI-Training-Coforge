from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from decimal import Decimal


# Common Order Properties
class OrderBase(BaseModel):

    order_reference: str = Field(
        ...,
        min_length=1,
        max_length=150
    )

    order_amount: Decimal = Field(
        ...,
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    payment_method: str = Field(
        ...,
        min_length=1,
        max_length=100
    )

    customer_id: int = Field(
        ...,
        gt=0
    )

    status: str = Field(
        default="Active",
        pattern="^(Active|Inactive)$"
    )


# Create Order
class OrderCreate(OrderBase):
    pass


# Update Order
class OrderUpdate(BaseModel):

    order_reference: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=150
    )

    order_amount: Optional[Decimal] = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    payment_method: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    customer_id: Optional[int] = Field(
        default=None,
        gt=0
    )

    status: Optional[str] = Field(
        default=None,
        pattern="^(Active|Inactive)$"
    )


# Order Response
class OrderResponse(OrderBase):
    order_id: int

    model_config = ConfigDict(from_attributes=True)