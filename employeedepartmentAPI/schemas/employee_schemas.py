from decimal import decimal

frompydantic import(
    BaseModel,
    Field,
    EmailStr,
    Configdict


)

from schemas.employee_schemas import EmployeeResponse


# Common Employee properties
class EmployeeBase(BaseModel):
    employee_name: str = Field(
        min_length = 2
        max_length = 100
    )
     email: EmailStr = Field(max_length=150)

     salary: Decimal = Field (
        gt=0
        max_digits=12,
        decimal_places=2
     )

     city: str = Field(
        min_length=2,
        max_length=100
     )
      class EmployeeCreate(EmployeeBase):
        pass



      # Employee response model
    class EmployeeResponse(EmployeeBase):
        employee_id: int
        departments:list[DepartmentResponse]=Field(
            default_factory=list
        )
 
        model_config=ConfigDict(
            from_attributes=True
        )