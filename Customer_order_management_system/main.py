from fastapi import FastAPI, Depends, status, Form
from sqlalchemy.orm import Session

from config.database import Base, engine, get_db

from models.customer_model import Customer
from models.order_model import Order

from schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from schemas.order_schema import (
    OrderCreate,
    OrderUpdate,
    OrderResponse
)

from services import customer_services, order_services


# Create Database Tables
Base.metadata.create_all(bind=engine)


# FastAPI Application
app = FastAPI(
    title="Customer Order Management API",
    description="FastAPI with MySQL, SQLAlchemy, CRUD Operations and Exception Handling",
    version="1.0.0"
)


# ----------------------------------
# APPLICATION ENDPOINT
# ----------------------------------

@app.get("/", tags=["Application"])
def home():
    return {
        "message": "Welcome to Customer Order Management API"
    }


# ==================================
# CUSTOMER ENDPOINTS
# ==================================


# 1. CREATE CUSTOMER
@app.post(
    "/customers/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Customers"]
)
def create_customer(
    request: CustomerCreate,
    db: Session = Depends(get_db)
):

    return customer_services.create_customer(db, request)


# 2. GET ALL CUSTOMERS
@app.get(
    "/customers/",
    response_model=list[CustomerResponse],
    tags=["Customers"]
)
def get_all_customers(
    db: Session = Depends(get_db)
):
    return customer_services.get_all_customers(db)


# 3. GET CUSTOMER BY ID
@app.get(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
    tags=["Customers"]
)
def get_customer_by_id(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return customer_services.get_customer_by_id(
        db,
        customer_id
    )


# 4. UPDATE CUSTOMER
@app.put(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
    tags=["Customers"]
)
def update_customer(
    customer_id: int,
    request: CustomerUpdate,
    db: Session = Depends(get_db)
):
    return customer_services.update_customer(
        db,
        customer_id,
        request
    )


# 5. DELETE CUSTOMER
@app.delete(
    "/customers/{customer_id}",
    tags=["Customers"]
)
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return customer_services.delete_customer(
        db,
        customer_id
    )


# ==================================
# ORDER ENDPOINTS
# ==================================


# 6. CREATE ORDER
@app.post(
    "/orders/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Orders"]
)
def create_order(
    request: OrderCreate,
    db: Session = Depends(get_db)
):
    return order_services.create_order(db, request)


# 7. GET ALL ORDERS
@app.get(
    "/orders/",
    response_model=list[OrderResponse],
    tags=["Orders"]
)
def get_all_orders(
    db: Session = Depends(get_db)
):
    return order_services.get_all_orders(db)


# 8. GET ORDER BY ID
@app.get(
    "/orders/{order_id}",
    response_model=OrderResponse,
    tags=["Orders"]
)
def get_order_by_id(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_services.get_order_by_id(
        db,
        order_id
    )


# 9. UPDATE ORDER
@app.put(
    "/orders/{order_id}",
    response_model=OrderResponse,
    tags=["Orders"]
)
def update_order(
    order_id: int,
    request: OrderUpdate,
    db: Session = Depends(get_db)
):
    return order_services.update_order(
        db,
        order_id,
        request
    )


# 10. DELETE ORDER
@app.delete(
    "/orders/{order_id}",
    tags=["Orders"]
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_services.delete_order(
        db,
        order_id
    )