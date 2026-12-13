from pydantic import (
    BaseModel,
    Field,
    ConfigDict,

)

from typing import Optional


# Common Customer Properties
class CustomerBase(BaseModel):
    customer_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=255
    )

    status: str = Field(
        default="Active",
        pattern="^(Active|Inactive)$"
    )


# Create Customer
class CustomerCreate(CustomerBase):
    pass


# Update Customer
class CustomerUpdate(BaseModel):
    customer_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=255
    )

    status: Optional[str] = Field(
        default=None,
        pattern="^(Active|Inactive)$"
    )


# Customer Response
class CustomerResponse(BaseModel):
    customer_id: int
    customer_name: str
    description: Optional[str] = None
    status: str

    model_config = ConfigDict(from_attributes=True)