# 自习室使用统计工具（关卡 2 素材）
#
# 用法：
#   python acc_02_read.py study_demo.txt
#   python acc_02_read.py study_demo.txt day
#   python acc_02_read.py study_demo.txt seat 3
#
# 数据文件每行：日期 学号 座位号 分钟数
# 空行、# 开头的行忽略；格式不对的行跳过
# 目标：
#   1) 默认：列出每条记录 + 打印汇总
#   2) day：按天统计总分钟
#   3) seat 座位号：列出这个座位的全部记录并合计

import sys

USAGE = "用法：python acc_02_read.py study_demo.txt [day | seat 座位号]"


def parse_line(line):
    parts = line.split()
    if len(parts) != 4:
        return None
    date = parts[0]
    student = parts[1]
    seat = parts[2]
    minutes = int(parts[3])
    if minutes <= 0:
        return None
    return (date, student, seat, minutes)


def load_records(path):
    records = []
    fh = open(path, encoding="utf-8")
    for line in fh:
        text = line.strip()
        if text == "" or text.startswith("#"):
            continue
        rec = parse_line(text)
        if rec is not None:
            records.append(rec)
    fh.close()
    return records


def total_visits(records):
    return len(records)


def total_minutes(records):
    total = 0
    for rec in records:
        total = total + rec[3]
    return total


def unique_students(records):
    names = []
    for rec in records:
        if rec[1] not in names:
            names.append(rec[1])
    return names


def minutes_by_day(records):
    days = {}
    for rec in records:
        date = rec[0]
        minutes = rec[3]
        days[date] = days.get(date, 0) + minutes
    return days


def minutes_by_seat(records):
    seats = {}
    for rec in records:
        seat = rec[2]
        minutes = rec[3]
        seats[seat] = seats.get(seat, 0) + minutes
    return seats


def busiest_in(totals):
    best_name = ""
    best_value = -1
    for name in totals:
        if totals[name] > best_value:
            best_value = totals[name]
            best_name = name
    return best_name


def avg_minutes(records):
    visits = total_visits(records)
    if visits == 0:
        return 0.0
    return total_minutes(records) / visits


def build_summary(records):
    days = minutes_by_day(records)
    seats = minutes_by_seat(records)
    return {
        "visits": total_visits(records),
        "total": total_minutes(records),
        "students": len(unique_students(records)),
        "avg": avg_minutes(records),
        "top_seat": busiest_in(seats),
        "busiest_day": busiest_in(days),
        "active_days": len(days),
    }


def print_records(records):
    for rec in records:
        print(rec[0], rec[1], "座位", rec[2], rec[3], "分钟")


def print_summary(summary):
    print("=== 自习统计 ===")
    print("记录条数：", summary["visits"])
    print("总分钟：", summary["total"])
    print("活跃学生数：", summary["students"])
    print("平均每次分钟：", summary["avg"])
    print("使用最多的座位：", summary["top_seat"])
    print("最忙的一天：", summary["busiest_day"])
    print("活跃天数：", summary["active_days"])


def print_days(records):
    days = minutes_by_day(records)
    print("按天统计：")
    for date in days:
        print("  ", date, "->", days[date], "分钟")


def print_seat(records, seat):
    found = []
    for rec in records:
        if rec[2] == seat:
            found.append(rec)
    if len(found) == 0:
        print("这个座位没有记录：", seat)
        return
    total = 0
    for rec in found:
        print(rec[0], rec[1], rec[3], "分钟")
        total = total + rec[3]
    print("合计：", total, "分钟")


def main():
    if len(sys.argv) < 2:
        print(USAGE)
        return
    path = sys.argv[1]
    records = load_records(path)

    if len(sys.argv) < 3:
        print_records(records)
        print_summary(build_summary(records))
        return

    command = sys.argv[2]
    if command == "day":
        print_days(records)
    elif command == "seat":
        if len(sys.argv) < 4:
            print(USAGE)
            return
        print_seat(records, sys.argv[3])
    else:
        print(USAGE)


main()
