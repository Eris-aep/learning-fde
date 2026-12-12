import sys

LOG_PATH = "sample_access.txt"
SLOW_MS = 100


def load_lines(path=LOG_PATH):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = []
            for line in f:
                line = line.strip()
                if line:
                    lines.append(line)
        return lines
    except FileNotFoundError:
        print("找不到日志文件：", path)
        return []


def split_line(line):
    parts = line.split()
    if len(parts) < 7:
        return None
    return parts


def count_by_ip(lines):
    counts = {}
    for line in lines:
        parts = split_line(line)
        if parts is None:
            continue
        ip = parts[2]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def count_by_path(lines):
    counts = {}
    for line in lines:
        parts = split_line(line)
        if parts is None:
            continue
        path = parts[4]
        counts[path] = counts.get(path, 0) + 1
    return counts


def count_by_status(lines):
    codes = []
    for line in lines:
        parts = split_line(line)
        if parts is None:
            continue
        codes.append(parts[5])
    result = {}
    for code in codes:
        if code in result:
            result[code] = result[code] + 1
        else:
            result[code] = 1
    return result


def slow_requests(lines, threshold=SLOW_MS):
    result = []
    for line in lines:
        parts = split_line(line)
        if parts is None:
            continue
        cost = int(parts[6])
        if cost >= threshold:
            result.append((parts[2], parts[4], cost))
    return result


def print_table(title, counts):
    print(title)
    for key in counts:
        print("  ", key, "->", counts[key], "次")


def report(lines):
    print("=== 访问报告 ===")
    print("日志总行数：", len(lines))

    by_ip = count_by_ip(lines)
    by_status = count_by_status(lines)

    print("统计到：", sum(by_ip.values()))
    print()

    print_table("按 IP 统计：", by_ip)
    print()
    print_table("按状态码统计：", by_status)
    print()

    slow = slow_requests(lines)
    print("慢请求（>=", SLOW_MS, "ms）共", len(slow), "条")
    for item in slow:
        print("  ", item)


def main():
    if len(sys.argv) < 2:
        print("用法：python day22_read.py [report|ip|status|slow]")
        return

    command = sys.argv[1]
    lines = load_lines()
    if not lines:
        return

    if command == "report":
        report(lines)
    elif command == "ip":
        print_table("按 IP 统计：", count_by_ip(lines))
    elif command == "status":
        print_table("按状态码统计：", count_by_status(lines))
    elif command == "path":
        print_table("按接口路径统计：", count_by_path(lines))
    elif command == "slow":
        slow = slow_requests(lines)
        print("慢请求共", len(slow), "条")
        for item in slow:
            print("  ", item)
    else:
        print("未知命令：", command)


if __name__ == "__main__":
    main()
