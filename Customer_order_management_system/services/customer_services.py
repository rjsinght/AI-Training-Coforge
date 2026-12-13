from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import HTTPException, status

from models.customer_model import Customer
from schemas.customer_schema import CustomerCreate, CustomerUpdate


# CREATE CUSTOMER
def create_customer(db: Session, request: CustomerCreate):

    customer = Customer(**request.model_dump())

    try:
        db.add(customer)
        db.commit()
        db.refresh(customer)

        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer already exists or violates a database constraint"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while creating customer"
        )


# GET ALL CUSTOMERS
def get_all_customers(db: Session):

    return db.query(Customer).all()


# GET CUSTOMER BY ID
def get_customer_by_id(db: Session, customer_id: int):

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    return customer


# UPDATE CUSTOMER
def update_customer(
    db: Session,
    customer_id: int,
    request: CustomerUpdate
):

    customer = get_customer_by_id(db, customer_id)

    update_data = request.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(customer, key, value)

    try:
        db.commit()
        db.refresh(customer)

        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer update violates a database constraint"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while updating customer"
        )


# DELETE CUSTOMER
def delete_customer(db: Session, customer_id: int):

    customer = get_customer_by_id(db, customer_id)

    try:
        db.delete(customer)
        db.commit()

        return {"message": "Customer deleted successfully"}

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete customer with existing orders"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while deleting customer"
        )