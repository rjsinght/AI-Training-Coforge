from sqlalchemy import(
    Column,
    Integer,
    String,
    CheckConstrain,
    ForeignKey
)
 
from sqlalchemy.orm import relationship
from config.database import Base
 
class Department(Base):
 
    __tablename__="departments"
    department_id=Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
 
    department_name=Column(
        String(100),
        nullable=False
    )
 
 
    location=Column(
        String(100),
        nullable=False
    )
 
    # Foreign Key
    employee_id=Column(
        Integer,
        ForeignKey("employee.employee_id"),
        nullable=False
    )
 # realtionship with employee
    employee = relationship(
        "employee",
        back_populates= "departments"
    )