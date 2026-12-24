#「客户老忘买东西，想弄个小本子，记一下要买的东西和价格，能看全部，还能算一共要花多少钱。」
import sqlite3,sys

conn = sqlite3.connect("blind_05.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS buys (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT, 
        price INTEGER)
""")


def add_buys(name, price):
    conn.execute("INSERT INTO buys(name, price) VALUES(?, ?)", (name, price))
    conn.commit()
    return {"ok": True}


def list_buys():
    result = []
    rows = conn.execute("SELECT * from buys").fetchall()
    for row in rows:
        result.append(row)
    return result

def total_buys(shuju):
    total = 0
    for jiage in shuju:
        total = total + jiage[2]
    return total


def main():
    if len(sys.argv) < 2:
        print("正确的使用方法：[E:\python\BT\python.exe blind_05.py add|list|total]")
        return None
    
    if len(sys.argv) >= 4 and sys.argv[1] == "add":
        name = str(sys.argv[2]); price = int(sys.argv[3])
        add_buys(name, price)
        print(f"已添加 {name}, 价格：{price}")
        return
    else:
        print("内容错误")
    
    if len(sys.argv) >= 2 and sys.argv[1] == "list":
        print("预购记录：")
        for listbuys in list_buys():
            print(listbuys)
    
    if len(sys.argv) >= 2 and sys.argv[1] == "total":
        print("物品价格总和：")
        print(" ", total_buys(list_buys()))
    
if __name__ == "__main__":
    main()