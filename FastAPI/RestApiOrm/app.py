from sqlalchemy import *
from fastapi import *
import os
from dotenv import load_dotenv

load_dotenv()

DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_POST") 
DB_NAME=os.getenv("DB_NAME")

app=FastAPI(title="CRUD APPLICATION")
print(DB_NAME)