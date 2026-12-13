from sqlalchemy import Column, Integer, String, Numeric

from sqlalchemy.orm import relationship 

from config.database import Base

class employee(Base):
    __tablename__ = "employees"
    employee_id= Column(
        Integer,
        primary_key= True,
        autoincrement= True
    )


    employee_name = Column(
        String(150),


    )

    email= Column(
        String(100),
        unique=True,
        nullable=False,

    )

    salary= Column (
        Numeric(12,2),
        nullable=False
    )

    city = Column(
        String(100),
        nullable=False
        
    )
    
    department= relationship(
        "department",
        back_populates="employee",
        cascade="all, delete-orphan"
    )

