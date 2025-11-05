from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()
class Customer(db.models):
    id=db.column(db.integer,primary_key=True)
    name=db.column(db.string(100),nullable=False)
    email=db.column(db.string(100),nullable=False,unique=True)
    password=db.column(db.string(100),nullable=True)
    phone=db.column(db.integer,nullable=True,unique=True)
    gender=db.column(db.string(10),nullable=False)
