"""
prep_01_bug.py —— 大验收预备 · 找 bug 题（约 40 行）

一个便签接口，两条需求：
1. DELETE /notes/{note_id} 删除一条便签：
   - 删掉之后要真正落盘（重启服务后不能再回来）；
   - 这个 id 不存在时，必须返回 404。
2. GET /notes/count 返回 {"count": 当前条数}。

需求 1 有两处没满足（需求 2 实现正确，不用查）。
任务：指出哪一行、为什么错、怎么改。改好后自己实跑验证（怎么跑随你，浏览器 /docs 或 curl 都行）。
"""
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()
conn = sqlite3.connect("prep_01.db", check_same_thread=False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY,
        title TEXT)
""")
conn.commit()


class NewNote(BaseModel):
    title: str


@app.get("/notes")
def list_notes():
    rows = conn.execute("SELECT id, title FROM notes").fetchall()
    return [{"id": r[0], "title": r[1]} for r in rows]


@app.get("/notes/count")
def count_notes():
    row = conn.execute("SELECT COUNT(*) FROM notes").fetchone()
    return {"count": row[0]}


@app.post("/notes")
def add_note(item: NewNote):
    conn.execute("INSERT INTO notes (title) VALUES (?)", (item.title,))
    conn.commit()
    return {"ok": True}


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    cursor = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code= 404,detail= "id 不存在")
    conn.commit()
    return {"ok": True}
