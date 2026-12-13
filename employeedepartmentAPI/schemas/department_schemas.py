from pydantic import(
    BaseModel,
    Field,
    EmailStr,
    Configdict


)

from schemas.department_schemas import DepartmentResponse


# Common Employee properties
class department(BaseModel):
    department_name = Field(
        min_length = 2
        max_length = 100
    )
     location:str= Field(
        min_length=2
        max_length=100
     )

     salary: Decimal = Field (
        gt=0
        max_digits=12,
        decimal_places=2
     )

     city: str = Field(
        min_length=2,
        max_length=100
     )
    class departmentcreate(departmentbase):
        employee_id: int = field(gt=0)

    class departmentResponse (departmentcreate):
        department_id:int
 
        model_config=ConfigDict(
            from_attributes=True
        )