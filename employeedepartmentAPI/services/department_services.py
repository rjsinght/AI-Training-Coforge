from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
 
from models.department_model import Department
from schemas.department_schemas import DepartmentResponse
from config.logger import logger
 
 
# CREATE DEPARTMENT
def create_department(request, db: Session):
 
    try:
        # Check whether department already exists
        existing_department = db.query(Department).filter(
            Department.department_name == request.department_name
        ).first()
 
        if existing_department:
            logger.warning("Department already exists")
 
            raise HTTPException(
                status_code=400,
                detail="Department already exists"
            )
 
        # Create department object
        department = Department(
            **request.model_dump()
        )
 
        # Add department to database
        db.add(department)
 
        # Commit transaction
        db.commit()
 
        # Refresh department object
        db.refresh(department)
 
        logger.info("Department created successfully")
 
        return department
 
    except HTTPException:
        raise
 
    except IntegrityError as e:
        db.rollback()
 
        logger.error(f"Database integrity error: {e}")
 
        raise HTTPException(
            status_code=400,
            detail="Department already exists or conflicts"
        )
 
    except SQLAlchemyError as e:
        db.rollback()
 
        logger.error(f"Database error: {e}")
 
        raise HTTPException(
            status_code=500,
            detail="Internal database error"
        )