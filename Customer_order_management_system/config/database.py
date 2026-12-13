from sqlalchemy import create_engine, URL

from sqlalchemy.orm import (
    
    sessionmaker,
    declarative_base
)

from config.settings import (

DB_HOST,
DB_NAME,
DB_PASSWORD,
DB_PORT,
DB_USER

)
# CREATE DATABASE CONNECTION URL

DATABASE_URL= URL.create(
    drivername= "mysql+pymysql",
    username= DB_USER,
    password= DB_PASSWORD,
    host= DB_HOST,
    port= DB_PORT,
    database=DB_NAME

)

# CREATE ENGINE

engine = create_engine(

    DATABASE_URL
)
#create database session

Sessionlocal= sessionmaker(
    bind= engine,
    autocommit= False,
    autoflush= False

)

# base class for models
Base= declarative_base()

def get_db():

    db = Sessionlocal()

    try:

     yield db;

    finally:

        db.close