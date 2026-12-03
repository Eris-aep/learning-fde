from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()
conn = sqlite3.connect("new.db",check_same_thread=False)
conn.execute("CREATE TABLE If NOT EXISTS new (id INTEGER PRIMARY KEY,text TEXT,done INTEGER DEFAULT 0)")

class  NewToDo(BaseModel):
    text: str

@app.get("/todos")
def todos_get():
    rows = conn.execute("SELECT * FROM new").fetchall()
    relust = []
    for row in rows:
        relust.append({"id":row[0], "text":row[1], "done":row[2]})
    return relust

@app.post("/todos")
def todos_post(item: NewToDo):
    conn.execute("INSERT INTO new(text,done) VALUES(?,?)", (item.text,0))
    conn.commit()
    return {"ok": True}
