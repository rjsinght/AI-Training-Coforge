from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
 
from models.employee_model import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeBase
from config.logger import logger
 
 
# CREATE EMPLOYEE
def create_employee(request: EmployeeCreate, db: Session):
 
    try:
        # Check whether employee email already exists
        existing_employee = db.query(Employee).filter(
            Employee.email == request.email
        ).first()
 
        if existing_employee:
            logger.warning("Employee email already exists")
 
            raise HTTPException(
                status_code=400,
                detail="Employee email already exists"
            )
 
        # Create employee object
        employee = Employee(
            **request.model_dump()
        )
 
        # Add employee to database
        db.add(employee)
 
        # Commit transaction
        db.commit()
 
        # Refresh employee object
        db.refresh(employee)
 
        logger.info("Employee created successfully")
 
        return employee
 
    except HTTPException:
        raise
 
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Database integrity error: {e}")
 
        raise HTTPException(
            status_code=409,
            detail="Employee already exists or conflicts"
        )
 
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error: {e}")
 
        raise HTTPException(
            status_code=500,
            detail="Internal database error"
        )