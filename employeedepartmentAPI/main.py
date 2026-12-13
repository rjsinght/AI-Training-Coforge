from fastapi import FastAPI, HTTPException, Form
from sqlalchemy.exc import SQLAlchemyError
 
# DATABASE IMPORTS
from config.database import engine, Base
 
# MODEL IMPORTS
from models.employee_model import employee
from models.department_model import Department
 
# ROUTER IMPORTS
#from routers.employee_router import router as employee_router
#from routers.department_router import router as department_router
 
# LOGGER IMPORT
#from logger import logger
 
 
# CREATE DATABASE TABLES
#try:
   # Base.metadata.create_all(bind=engine)
    #logger.info("Database tables created successfully")
 
#except SQLAlchemyError as e:
    #logger.error(f"Unable to initialize database tables: {e}")
    #raise
 
 
# CREATE FASTAPI APPLICATION
app = FastAPI(
    title="Employee Department Management API",
    description="FastAPI with MySQL, Logging and Exception Handling",
    version="1.0.0"
)
 
 
# APPLICATION ENDPOINTS
 
@app.get("/", tags=["Application"])
def home():
    return {
        "message": "Welcome to the Employee Department Management API"
    }
 
 
@app.get("/health", tags=["Application"])
def health_check():
    return {
        "status": "Application is running"
    }


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id
    }


@app.post("/employee/form")
def create_employee(
    name: str = Form(...),
    age: int = Form(...),
    email: str = Form(...),
    salary: float = Form(...)
):
    

    return {
        "name": name,
        "age": age,
        "email": email,
        "salary": salary
    }
 
 
# EMPLOYEE ROUTER
#app.include_router(
#    employee_router,
 #  tags=["Employees"]
#)
 
 
# DEPARTMENT ROUTER
#app.include_router(
  #  department_router,
    #prefix="/departments",
    #tags=["Departments"]
#)
 
 
# GLOBAL EXCEPTION HANDLER
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unexpected error: {exc}")
 
    return HTTPException(
        status_code=500,
        detail="Internal Server Error"
    )