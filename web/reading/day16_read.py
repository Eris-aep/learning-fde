"""
grade_api.py —— 学生成绩管理 API（来自开源小项目 gradebook 的简化版，约 100 行）

功能：
- GET  /students          学生列表（按分数从高到低）
- POST /students          新增学生（姓名 + 分数）
- GET  /stats             统计：人数、平均分、最高分、最低分

启动：python -m uvicorn grade_api:app --reload
数据：同目录 grade.db（首次启动自动建表）

背景：这份代码来自一个真实开源项目，作者当时为了"简单"把分数存成了文本类型。
线上跑了一个学期都正常，直到有一批满分学生出现。
"""
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
conn = sqlite3.connect("grade.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    score INTEGER NOT NULL,
    created TEXT DEFAULT (datetime('now', 'localtime'))
)
""")
conn.commit()


class NewStudent(BaseModel):
    name: str
    score: int


def row_to_dict(row):
    return {
        "id": row[0],
        "name": row[1],
        "score": row[2],
        "created": row[3],
    }


@app.get("/students")
def list_students():
    rows = conn.execute(
        "SELECT * FROM students ORDER BY score DESC"
    ).fetchall()
    return [row_to_dict(r) for r in rows]


@app.post("/students")
def add_student(item: NewStudent):
    if item.name.strip() == "":
        raise HTTPException(status_code=400, detail="姓名不能为空")
    if item.score < 0 or item.score > 100:
        raise HTTPException(status_code=400, detail="分数必须是 0-100")
    conn.execute(
        "INSERT INTO students (name, score) VALUES (?, ?)",
        (item.name, item.score),
    )
    conn.commit()
    return {"ok": True}


@app.post("/students/{student_id}/delete")
def delete_student(student_id: int):
    cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail=f"学生 {student_id} 不存在")
    return {"ok": True}


@app.get("/stats")
def stats():
    total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    if total == 0:
        return {"total": 0, "average": None, "max": None, "min": None}

    sum_score = conn.execute("SELECT SUM(score) FROM students").fetchone()[0]
    max_score = conn.execute("SELECT MAX(score) FROM students").fetchone()[0]
    min_score = conn.execute("SELECT MIN(score) FROM students").fetchone()[0]

    return {
        "total": total,
        "average": round(sum_score / total, 1),
        "max": max_score,
        "min": min_score,
    }
