from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Student(BaseModel):
    id:int
    name:str
    marks:int

students=[]

@app.post("/student")
def create_student(student:Student):
   students.append(student)
   return {
       "message":"student created successfully",
       "student":student
   }
   
@app.get("/students")
def get_Students():
    return students

@app.get("/student/{id}")
def get_Student(id:int):
    for s in students:
        if s.id==id:
            return s
    return f"Student with id {id} not found"

@app.put("/student/{id}")
def update_student(id:int,student:Student):
    for s in students:
        if s.id==id:
            s.name=student.name
            s.marks=student.marks
            return f"student with id {id} updated successfully"
    return f"student with id {id} not found"

@app.delete("/student/{id}")
def delet_student(id:int):
    for s in students:
        if s.id==id:
            students.remove(s)
            return f"student with id {id} deleted successfully"
    return f"student with id {id} not found"