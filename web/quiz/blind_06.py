#我每个月水电费都记不清，想弄个小本子记一下月份和交了多少，能看全部，还能算一共交了多少。
import sqlite3,sys
from pydantic import BaseModel

conn = sqlite3.connect("blind_06.db",check_same_thread= False)
conn.execute("""
    CREATE TABLE IF NOT EXISTS bills (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        month TEXT, 
        amount INTEGER)
""")

# class lei(BaseModel):
#     month: str
#     amount: int


def chaxun():
    result = []
    rows = conn.execute("SELECT * FROM bills").fetchall()
    for row in rows:
        result.append(row)
    return result


def tongji():
    total = 0
    result = []
    rows = conn.execute("SELECT amount FROM bills").fetchall()

    for row in rows:
        result.append(int(row[0]))
    
    for zhi in result:
        total = total + zhi
    return total


def zhifu(yue:str,qian:int):
    conn.execute("INSERT INTO bills(month, amount) VALUES(?, ?)", (str(yue), int(qian)))
    conn.commit()
    return {"ok": True}


def main():

    if len(sys.argv) < 2:
        print("正确用法：E:\python\BT\python.exe blind_06.py pay|list|total")
        return None

    if sys.argv[1] == "list" and len(sys.argv) >= 2:
        for cha in chaxun():
            print(cha)

    if sys.argv[1] == "total" and len(sys.argv) >= 2:
        print(tongji())

    if sys.argv[1] == "pay" and len(sys.argv) >= 4:
        print(zhifu(sys.argv[2],sys.argv[3]))

main()