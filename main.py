from fastapi import FastAPI
app=FastAPI()

@app.get("/hello")
def hello():
    return {"message":"Hello"}

@app.get("/hello/{name}")
def hello_name(name:str):
    return {"message":f"hello {name}"}

@app.get("/id/{id}/name/{name}")
def get_info(id:int,name:str):
    return {"id":id,"name":name}

@app.get("/search")
def search(name:str,age:int):
    return {"name":name,"age":age}

@app.get("/square/{num}")
def square(num:int):
    return {"number":num,
            "square":num**2}

@app.get("/table/{num}")
def table(num:int):
    result=[]
    for i in range(1,11):
        result.append(f"{num} X {i}={num*i}")
    return result