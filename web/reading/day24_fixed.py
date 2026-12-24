# -*- coding: utf-8 -*-
# 阅读打卡记录统计工具
# 数据文件每行格式：日期 书名 页数
import sys


def parse_line(line):
    # 把一行文本解析成一条记录，格式不对返回 None
    parts = line.split()
    if len(parts) != 3:
        return None
    day = parts[0]
    if len(day) != 10 or day[4] != "-" or day[7] != "-":
        return None
    try:
        pages = int(parts[2])
    except ValueError:
        return None
    if pages <= 0:
        return None
    return {"day": day, "book": parts[1], "pages": pages}


def load_records(path):
    records = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line[0] == "#":
                    continue
                rec = parse_line(line)
                if rec is None:
                    print("跳过无法解析的行：", line)
                    continue
                records.append(rec)
    except FileNotFoundError:
        print("找不到记录文件：", path)
    return records


def total_pages(records):
    total = 0
    for rec in records:
        total = total + rec["pages"]
    return total


def pages_by_day(records):
    days = {}
    for rec in records:
        day = rec["day"]
        days[day] = days.get(day, 0) + rec["pages"]
    return days


def pages_by_book(records):
    books = {}
    for rec in records:
        book = rec["book"]
        books[book] = books.get(book, 0) + rec["pages"]
    return books


def count_days(records):
    zongtianshu = {}
    
    for ts in records:
        gts = ts["day"]
        zongtianshu[gts] = zongtianshu.get(gts,0) + 1
    return len(zongtianshu)


def busiest_day(by_day):
    if not by_day:
        return None
    best_day = None
    best_pages = -1
    for day in by_day:
        if by_day[day] > best_pages:
            best_day = day
            best_pages = by_day[day]
    return best_day


def top_book(by_book):
    if not by_book:
        return None
    best_book = None
    best_pages = -1
    for book in by_book:
        if by_book[book] > best_pages:
            best_book = book
            best_pages = by_book[book]
    return best_book


def build_summary(records):
    if not records:
        return None
    by_day = pages_by_day(records)
    by_book = pages_by_book(records)
    total = total_pages(records)
    days = count_days(records)
    top_name = top_book(by_book)
    day_name = busiest_day(by_day)
    return {
        "count": len(records),
        "total": total,
        "days": days,
        "avg": total / days,
        "by_book": by_book,
        "top_book": top_name,
        "top_book_pages": by_book[top_name],
        "top_day": day_name,
        "top_day_pages": by_day[day_name],
    }


def print_records(records):
    if not records:
        print("（没有记录）")
        return
    for rec in records:
        print("  ", rec["day"], rec["book"], rec["pages"], "页")


def print_table(title, counts):
    if not counts:
        print(title, "（空）")
        return
    print(title)
    for name in counts:
        print("  ", name, "->", counts[name], "页")


def print_summary(summary):
    if summary is None:
        print("没有可统计的记录")
        return
    print("=== 阅读摘要 ===")
    print("记录条数：", summary["count"])
    print("总页数：", summary["total"])
    print("打卡天数：", summary["days"])
    print("日均页数：", summary["avg"])
    print("读得最多的书：", summary["top_book"], "（", summary["top_book_pages"], "页）")
    print("单日最多：", summary["top_day"], "（", summary["top_day_pages"], "页）")


def select_shu(records, shuming):
    result = []
    total = 0
    for rec in records:
        if rec["book"] == shuming:
            result.append(rec)
            total = total + rec["pages"]
    
    if not result:
        print("没有找到这本书的记录")
        return

    print(shuming, "的记录：")
    for rec in result:
        print(" ",rec['day'], rec['pages'], "页")
    print(f"合计：{total}页")
        

def main():
    if len(sys.argv) < 2:
        print("用法：python day24_read.py <记录文件> [list | top]")
        return
    path = sys.argv[1]
    records = load_records(path)

    if len(sys.argv) >= 3 and sys.argv[2] == "list":
        print_records(records)
        return

    if len(sys.argv) >= 3 and sys.argv[2] == "top":
        print_table("按书统计：", pages_by_book(records))
        return

    if len(sys.argv) >= 3 and sys.argv[2] == "book":
        select_shu(records, sys.argv[3])
        return
    
    print_records(records)
    print()
    print_summary(build_summary(records))


if __name__ == "__main__":
    main()