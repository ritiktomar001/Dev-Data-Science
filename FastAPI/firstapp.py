from fastapi import FastAPI
import pymysql as db

app = FastAPI()
@app.get("/")
def hello():
    return {"message": "Hello, World!"}

n1=200
n2=100
@app.get("/add")
def add():
    return {"sum": n1 + n2}

@app.get("/subtract")
def subtract():
    return {"difference": n1 - n2}

@app.get("/multiply")
def multiply():
    return {"product": n1 * n2}

def get_connection():
    return db.connect(
        host="localhost",
        user="root",
        password="root")

@app.get("/check_db")
def check_db():
    mydb = get_connection()
    cursor = mydb.cursor()
    # cursor.execute("SHOW TABLES;")
    if cursor==False:
        return "Database connection failed"
    else:
        return "Database connection successful"



if __name__ == "__main__":
    app.run(debug=True)


