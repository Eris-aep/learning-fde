from fastapi import FastAPI
import sqlite3

app = FastAPI()

conn = sqlite3.connect("todos.db",check_same_thread = False)
conn.execute("CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMAYR KEY, text TEXT, done INTEGER DEFAULT 0)")
conn.commit()

@app.get("/todos")
def todos():
    rows = conn.execute("SELECT * FROM todos").fetchall()
    reluts = []
    for row in rows:
        reluts.append({"id":row[0], "text":row[1], "done":row[2]})
    return reluts
    

@app.post("/todos")
def todos_post(text:str):
    conn.execute("INSERT INTO todos(text,done) VALUES(?,?)",(text,))
    conn.commit()
    return {"ok": True}
