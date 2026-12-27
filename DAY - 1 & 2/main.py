# DAY - 1 & 2 : Introduction to API; Introduction and theory of FastAPI; Building 1st API.

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {'message' : 'Hello World'}

@app.get("/about")
def about():
    return {'message' : 'campusx is an education platform where you can learn AI'}