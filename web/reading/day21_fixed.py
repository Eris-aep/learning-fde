import sqlite3
import sys

DB_PATH = "inventory.db"
PAGE_SIZE = 5


def connect(db_path=DB_PATH):
    conn = sqlite3.connect(db_path, check_same_thread= False)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def add_item(conn, name, category, price, stock):
    conn.execute(
        "INSERT INTO items (name, category, price, stock) VALUES (?, ?, ?, ?)",
        (name, category, price, stock),
    )
    conn.commit()
    return True


def count_items(conn):
    row = conn.execute("SELECT COUNT(*) FROM items").fetchone()
    return row[0]


def list_items(conn, fenlei=None, page=1):
    offset = (page - 1) * PAGE_SIZE
    if fenlei == None:
        rows = conn.execute(
            "SELECT id, name, category, price, stock FROM items ORDER BY id LIMIT ? OFFSET ?",
            (PAGE_SIZE, offset),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT id, name, category, price, stock FROM items WHERE category = ? ORDER BY id LIMIT ? OFFSET ?",
            (fenlei, PAGE_SIZE, offset),
        ).fetchall()
    return rows


def total_value(conn):
    rows = conn.execute("SELECT price, stock FROM items").fetchall()
    total = 0
    for row in rows:
        total = total + row[0] * row[1]
    return total


def low_stock(conn, threshold=5):
    rows = conn.execute(
        "SELECT name, stock FROM items WHERE stock < ? ORDER BY stock",
        (threshold,),
    ).fetchall()
    return rows


def search_items(conn, keyword):
    rows = conn.execute(
        "SELECT id, name, stock FROM items  WHERE name LIKE ?",
        ("%" + keyword + "%",),
    ).fetchall()
    return rows


def print_rows(rows):
    if not rows:
        print("（没有数据）")
        return
    for row in rows:
        print(row)


def seed(conn):
    data = [
        ("中性笔", "文具", 1.5, 200),
        ("A4 纸", "文具", 22.0, 60),
        ("订书机", "文具", 15.8, 12),
        ("保温杯", "日用", 45.0, 8),
        ("洗手液", "日用", 12.5, 4),
        ("台灯", "电器", 89.0, 3),
        ("插排", "电器", 35.0, 7),
        ("鼠标垫", "电器", 9.9, 30),
    ]
    for item in data:
        add_item(conn, item[0], item[1], item[2], item[3])


def main():
    conn = connect()
    if len(sys.argv) < 2:
        print("用法：python day21_read.py [init|list|total|low|search]")
        conn.close()
        return

    command = sys.argv[1]

    if command == "init":
        seed(conn)
        print("已写入示例数据，共", count_items(conn), "条")

    elif command == "list":
        page = 1
        if len(sys.argv) >= 3:
            page = int(sys.argv[2])
        fenlei = None
        if len(sys.argv) >= 4:
            fenlei = sys.argv[3]
        rows = list_items(conn, fenlei, page)
        N = len(rows)
        print("第", page, "页，总计", f"经过筛选后共 {N}", "条")
        print_rows(rows)
        
    elif command == "total":
        print("库存总值：", total_value(conn))

    elif command == "low":
        rows = low_stock(conn)
        print("库存不足 5 件的商品：")
        print_rows(rows)

    elif command == "search":
        if len(sys.argv) < 3:
            print("缺少关键字")
            conn.close()
            return
        rows = search_items(conn, sys.argv[2])
        print_rows(rows)

    else:
        print("未知命令：", command)

    conn.close()


if __name__ == "__main__":
    main()
