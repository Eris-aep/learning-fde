#   「学校丢了东西要登记。丢了的人来登记，捡到东西的也来登记，登记之后大家都能看到。」
from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel

app = FastAPI()

class lei(BaseModel):
    name: str
    place: str

conn = sqlite3.connect("acc_01.db", check_same_thread= False)

conn.execute("""
    CREATE TABLE IF NOT EXISTS lost (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT, 
        place TEXT)
""")


@app.get("/lost")
def zhao():
    result = []
    rows = conn.execute("SELECT * FROM lost").fetchall()
    for row in rows:
        result.append({"id": row[0], "name": row[1], "place": row[2]})
    return result


@app.post("/lost")
def dengji(lei:lei):
    if lei.name.strip() == "":
        raise HTTPException(status_code= 400, detail="去掉首尾空格后为空 ")
    conn.execute("INSERT INTO lost(name, place) VALUES(?,?)", (lei.name, lei.place))
    conn.commit()
    return {"ok": True}