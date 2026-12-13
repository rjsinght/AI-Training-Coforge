import os
from  dotenv import load_dotenv

#load envirnoment variables
load_dotenv()

#Database configuration
DB_HOST= os.getenv("DB_HOST","localhost")
DB_PORT=int(os.getenv("DB_PORT","3306"))
DB_PASSWORD= os.getenv("PASSWORD","root")
DB_NAME= os.getenv("DB_NAME")
DB_USER=os.getenv("DB_USER","root")

APP_NAME= os.getenv("customer_order_API")
LOG_LEVEL=os.getenv("LOG_LEVEL","INFO")