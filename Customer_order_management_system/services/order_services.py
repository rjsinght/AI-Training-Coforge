from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import HTTPException, status

from models.order_model import Order
from models.customer_model import Customer

from schemas.order_schema import OrderCreate, OrderUpdate


# CHECK CUSTOMER EXISTS
def check_customer(db: Session, customer_id: int):

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    return customer


# CREATE ORDER
def create_order(db: Session, request: OrderCreate):

    check_customer(db, request.customer_id)

    order = Order(**request.model_dump())

    try:
        db.add(order)
        db.commit()
        db.refresh(order)

        return order

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Order violates a database constraint"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while creating order"
        )


# GET ALL ORDERS
def get_all_orders(db: Session):

    return db.query(Order).all()


# GET ORDER BY ID
def get_order_by_id(db: Session, order_id: int):

    order = db.query(Order).filter(
        Order.order_id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


# UPDATE ORDER
def update_order(
    db: Session,
    order_id: int,
    request: OrderUpdate
):

    order = get_order_by_id(db, order_id)

    update_data = request.model_dump(exclude_unset=True)

    if "customer_id" in update_data:
        check_customer(db, update_data["customer_id"])

    for key, value in update_data.items():
        setattr(order, key, value)

    try:
        db.commit()
        db.refresh(order)

        return order

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Order update violates a database constraint"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while updating order"
        )


# DELETE ORDER
def delete_order(db: Session, order_id: int):

    order = get_order_by_id(db, order_id)

    try:
        db.delete(order)
        db.commit()

        return {"message": "Order deleted successfully"}

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while deleting order"
        )