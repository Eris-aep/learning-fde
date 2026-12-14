# 「班里要  登记考试成绩 ，我要能加分 、看全部 、算平均。」
from fastapi import FastAPI
import sqlite3, sys
from pydantic import BaseModel

app = FastAPI()

class lei(BaseModel):
    mz: str
    fs: int

conn = sqlite3.connect("blind_03.db", check_same_thread=False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT, 
        score INTEGER)
""")

@app.post("/students_cr")           #插入数据（登记考试成绩）
def students_cr(mz:str, fs:int):
    conn.execute("INSERT INTO students(name, score) VALUES(?,?)", (mz, fs))
    conn.commit()
    return {"ok": True}


@app.post("/students_jf")           #更新数据（加分）  
def students_jf(mz:str, fs:int):
    conn.execute("UPDATE students SET score = ? WHERE name = ?",(fs,mz))
    conn.commit()
    return {"ok": True}


@app.get("/students_cx")            #查询数据（看全部）
def students_cx():
    rows = conn.execute("SELECT * FROM students").fetchall()
    result = []
    for r in rows:
        result.append(r)
    return result


@app.get("/students_pj")            #算平均
def students_pj():
    rows = conn.execute("SELECT score FROM students").fetchall()
    zongfen = 0
    for r in rows:
        zongfen =  r[0] + zongfen
    renshu = len(rows)
    if renshu == 0:
        print("没有数据，无法计算平均分")
        return 0
    else:
        pjf = zongfen / renshu
        return pjf

def main():
    if len(sys.argv) < 2:
        print("用法：python day22_read.py [add 'name' 'score'|list|avg]")
        return
    
    command = sys.argv[1]

    if command == "add":
        mz = sys.argv[2]
        fs = int(sys.argv[3])
        print(students_cr(mz,fs))
    elif command == "list":
        for r in students_cx():
            print(r)
    elif command == "avg":
        print("平均分为：", students_pj())
    elif command == "jiafen":
        print(students_jf(sys.argv[2],sys.argv[3]))
    else:
        print("错误命令:", command)

main()