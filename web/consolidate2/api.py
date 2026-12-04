import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

conn = sqlite3.connect("items.db",check_same_thread=False)
conn.execute("CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY, name TEXT)")

@app.get("/items")
def get_itmes():
    rows = conn.execute("SELECT * FROM items").fetchall()
    result = []
    for r in rows:
        result.append({"id":r[0], "name": r[1]})
    return result

class NewItem(BaseModel):
    name: str

@app.post("/items")
def post_itmes(item: NewItem):
    if item.name.strip() == "":
        raise HTTPException(status_code = 400,detail="name值为空")
    else:
        conn.execute("INSERT INTO items(name) VALUES(?)",(item.name,))
        conn.commit()
        return {"ok": True}

app.mount("/static", StaticFiles(directory = "static"), name = "static")