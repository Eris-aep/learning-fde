from fastapi import FastAPI

app = FastAPI()

result = {"姓名": "Eris", "城市": "魔大陆", "目标": "最强剑圣"}

@app.get("/hello")
def hello():
    return "hello"

@app.get("/me")
def me():
    return result


@app.get("/add")
def add(a:int, b:int):
    return {"result": a + b}