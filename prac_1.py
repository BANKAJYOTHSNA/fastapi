from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
class Employee(BaseModel):
    id:int
    name:str
    salary:float

employees=[]
@app.post("/employee")
def createemployee(employee:Employee):
    employees.append(employee)
    return employee

@app.post("/employee1")
def create_employee(employee: Employee):
    annual_salary = employee.salary * 12
    return {
        "id": employee.id,
        "name": employee.name,
        "salary": employee.salary,
        "annual_salary": annual_salary
    }

@app.get("/employees")
def get_employee():
    return employees

class Number(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def add_numbers(a:int,b:int):
    return {
        "sum":a+b
    }
class Account(BaseModel):
    name:str
    amount:float

@app.post("/account")
def type(account:Account):
    if account.amount>1000:
        return {
            "name":account.name,
            "type":"premium"
        }
    else:
        return{
            "name":account.name,
            "type":"regular"
        }

@app.get("/accounts")
def getaccount():
    return Account