import os 
from dotenv import load_dotenv

#load envirnoment variables
load_dotenv()

#Database configuration
DB_HOST=os.getenv("DB_HOST", "localhost")
DB_PORT= int(os.getenv("DB_PORT","3306"))
DB_USER= os.getenv("DB_USER","root")
DB_PASSWORD= os.getenv("DB_PASSWORD")
DB_NAME= os.getenv("DB_NAME")

APP_NAME= os.getenv("employee department management API")
LOG_LEVEL=os.getenv("LOG_LEVEL","INFO")