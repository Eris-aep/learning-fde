# 「手机里联系人太多了，我想自己弄个小本子，能记人、能看到全部、能删掉不要的。」
import sqlite3,sys

conn = sqlite3.connect("blind_04.db",check_same_thread= False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT, 
        phone TEXT)
    """)


def insert(mz,hm):
    conn.execute("INSERT INTO contacts(name, phone) VALUES(?,?)", (mz,hm))
    conn.commit()
    return {"ok": True}


def select():
    rows = conn.execute("SELECT * FROM contacts").fetchall()
    return rows


def shanchu(mz):
    conn.execute("DELETE FROM contacts WHERE name = ?", (mz,))
    conn.commit()
    return {"ok": True}

def main():
    if len(sys.argv) < 2:
        print("正确用法 python.exe blind_04.py [add、list、remove]")
        return
    
    command = sys.argv[1]

    if command == "add":
        mz = sys.argv[2]
        hm = int(sys.argv[3])
        print(insert(mz, hm))

    elif command == "list":
        for r in select():
            print(r)

    elif command == "remove":
        mz = sys.argv[2]
        mingdan = conn.execute("SELECT name FROM contacts").fetchall()
        name_list = [row[0] for row in mingdan]
        if mz in name_list:
            print(shanchu(mz,))
        else:
            print("不存在这个人")
    else:
        print("未知行为指令")

main()