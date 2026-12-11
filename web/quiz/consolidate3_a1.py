from fastapi import FastAPI

app = FastAPI()

list = [
        {"id": 1, "title": "笔", "price": 3},
        {"id": 2, "title": "苹果", "price": 7},
        {"id": 3, "title": "书包", "price": 12},
    ]

@app.get("/books")
def get_books():
    return list