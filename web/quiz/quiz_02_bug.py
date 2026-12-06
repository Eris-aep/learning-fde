"""
quiz_02_bug.py —— 阶段小测 2 · 找 bug 题（约 35 行）

这是一个"便签"接口，需求如下：
- POST /notes 新增便签：标题去掉空格后为空 → 必须返回 400
- POST /notes/{id}/done 把便签标记完成：id 不存在 → 必须返回 404

现在代码跑起来不报错，但上面两条需求有不满足的地方。
任务：指出在哪一行、为什么、改好并实跑验证。
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()
conn = sqlite3.connect("quiz2.db", check_same_thread=False)
conn.execute(
    "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)"
)
conn.commit()


class NewNote(BaseModel):
    title: str


@app.get("/notes")
def list_notes():
    rows = conn.execute("SELECT * FROM notes").fetchall()
    result = []
    for r in rows:
        result.append({"id": r[0], "title": r[1], "done": r[2]})
    return result


@app.post("/notes")
def add_note(item: NewNote):
    if item.title.strip() == "":
        raise HTTPException(status_code=400, detail="标题不能为空")
    conn.execute("INSERT INTO notes (title) VALUES (?)", (item.title,))
    conn.commit()
    return {"ok": True}


@app.post("/notes/{note_id}/done")
def mark_done(note_id: int):
    cur = conn.execute("UPDATE notes SET done = 1 WHERE id = ?", (note_id,))
    if cur.rowcount == 0:
        raise HTTPException(status_code= 404, detail="id不存在")
    conn.commit()
    return {"ok": True}
