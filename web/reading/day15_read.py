"""
task_api.py —— 任务管理 API（来自开源小项目 tasklite 的简化版，约 100 行）

功能：
- GET  /tasks            任务列表（支持分页、按状态筛选）
- POST /tasks            创建任务
- POST /tasks/{id}/done  把任务标记完成
- GET  /stats            统计总数 / 待办数 / 已完成数 / 各优先级数量

启动：python -m uvicorn task_api:app --reload
数据：同目录下 tasks.db（首次启动自动建表）
"""
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
conn = sqlite3.connect("tasks.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    status TEXT DEFAULT 'todo',
    priority INTEGER DEFAULT 2,
    created TEXT DEFAULT (datetime('now', 'localtime'))
)
""")
conn.commit()


class NewTask(BaseModel):
    title: str
    priority: int = 2


def row_to_dict(row):
    return {
        "id": row[0],
        "title": row[1],
        "status": row[2],
        "priority": row[3],
        "created": row[4],
    }


@app.get("/tasks")
def list_tasks(status: str = "all", page: int = 1, size: int = 3):
    offset = (page - 1) * size
    if status == "all":
        rows = conn.execute(
            "SELECT * FROM tasks ORDER BY id LIMIT ? OFFSET ?",
            (size, offset),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM tasks WHERE status = ? ORDER BY id LIMIT ? OFFSET ?",
            (status, size, offset),
        ).fetchall()
    return [row_to_dict(r) for r in rows]


@app.post("/tasks")
def create_task(item: NewTask):
    if item.title.strip() == "":
        raise HTTPException(status_code=400, detail="title 不能为空")
    if item.priority < 1 or item.priority > 5:
        raise HTTPException(status_code=400, detail="priority 只能是 1-5")
    conn.execute(
        "INSERT INTO tasks (title, status, priority) VALUES (?, 'todo', ?)",
        (item.title, item.priority),
    )
    conn.commit()
    return {"ok": True}


@app.post("/tasks/{task_id}/done")
def finish_task(task_id: int):
    cur = conn.execute(
        "UPDATE tasks SET status = 'done' WHERE id = ?", (task_id,)
    )
    conn.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail=f"task {task_id} 不存在")
    return {"ok": True}


@app.get("/stats")
def stats():
    total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    todo = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'todo'"  
    ).fetchone()[0]
    done = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'done'"
    ).fetchone()[0]
    by_priority = conn.execute(
        "SELECT priority, COUNT(*) FROM tasks GROUP BY priority ORDER BY priority"
    ).fetchall()
    return {
        "total": total, 
        "todo": todo,
        "done": done,
        "by_priority": [{"priority": p, "count": c} for p, c in by_priority],
    }
