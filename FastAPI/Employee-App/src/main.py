from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_headers=["*"],
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_credentials=True,
)

class Employee(BaseModel):
    id:int
    name:str
    dept:str
    salary:int



employees = [
    {"id":1,"name":"Aryan", "dept":"IT","salary":20000},
    {"id":2,"name":"Raj", "dept":"EC","salary":10000},
]

@app.get("/")
def welcome():
    return "Welcome, Aryan"

@app.get("/employee")
def getEmployee():
    return employees

@app.post("/employee")
def addEmployee(employee):
    employees.append(employee)
    return employee

@app.delete("/employee/{employee_id}")
def delete_employee(employee_id: int):

    for emp in employees:
        if emp["id"] == employee_id:
            employees.remove(emp)
            return {"message": "Employee deleted successfully"}

    raise HTTPException(status_code=404, detail="Employee not found!")
