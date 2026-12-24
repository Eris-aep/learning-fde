from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel

app = FastAPI()
conn =  sqlite3.connect("quiz_03.db", check_same_thread = False)

conn.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        title TEXT, 
        content TEXT)
""")

class loadlei(BaseModel):
    title: str
    content: str

@app.get("/notes")
def chaxun():
    result = []
    rows = conn.execute("SELECT * FROM notes").fetchall()
    for row in rows:
        result.append({"id": row[0], "title": row[1], "content": row[2]})
    return result

    
@app.post("/notes")
def zengjia(zhi:loadlei):
    if zhi.title.strip() == "":
        raise HTTPException(status_code= 400,detail="内容为空")
    conn.execute("INSERT INTO notes(title, content) VALUES(?, ?)", (zhi.title, zhi.content))
    conn.commit()
    return {"ok": True}