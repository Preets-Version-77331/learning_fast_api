import json
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/students")
async def get_students(): 
    with open("student.json", "r") as file: 
        return json.load(file)