from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

conn = sqlite3.connect("books.db", check_same_thread = False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    price INTEGER)
""")

class LEI(BaseModel):
    title: str
    price: int

@app.get("/books")
def get_books():
    rows = conn.execute("SELECT * FROM books").fetchall()
    result = []
    for r in rows:
        result.append({"id": r[0], "title": r[1], "price": r[2]})
    return result


@app.post("/books")
def post_books(item:LEI):
    if item.title.strip() == "":
        raise HTTPException(status_code= 400, detail="内容不得为空") 
    if item.price < 1 or item.price > 999:
        raise HTTPException(status_code= 400, detail="输入值不在1~999之间")
    conn.execute("INSERT INTO books (title, price) VALUES(?,?)", (item.title, item.price))
    conn.commit()
    return {"ok": True}