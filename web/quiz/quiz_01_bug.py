import sqlite3
from fastapi import FastAPI

app = FastAPI()
conn = sqlite3.connect("quiz01.db", check_same_thread=False)
conn.execute("CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY, text TEXT, done INTEGER DEFAULT 0)")
conn.commit()

@app.get("/todos")
def list_todos():
    rows = conn.execute("SELECT * FROM todos").fetchall()
    result = []
    for row in rows:
        result.append({"id": row[0], "text": row[1], "done": row[2]})
    return result

@app.post("/todos")
def add_todo(text: str):
    conn.execute("INSERT INTO todos (text, done) VALUES (?, ?)", (text, 0))
    conn.commit()
    return {"ok": True}

# 现象：POST 返回 {"ok":true}，当次 GET 看得到新记录
# 但把服务重启（Ctrl+C 再启动）后，GET 里那条记录消失了
# 任务：找出为什么，改一行修好
