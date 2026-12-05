"""任务台账对账：读 web/TASKS.md，输出今天应做而未做的项。用法: python web/check_tasks.py"""
import re
import sys
from datetime import date
from pathlib import Path

TASKS = Path(__file__).parent / "TASKS.md"
TODAY = date.today()


def parse_md_date(text: str):
    """从单元格里提取日期：YYYY-MM-DD 优先，其次 MM-DD（默认 2026）。"""
    m = re.search(r"(20\d{2})-(\d{2})-(\d{2})", text)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"(\d{2})-(\d{2})", text)
    if m:
        return date(2026, int(m.group(1)), int(m.group(2)))
    return None


def main() -> int:
    if not TASKS.exists():
        print(f"[错误] 找不到台账：{TASKS}")
        return 2

    lines = TASKS.read_text(encoding="utf-8").splitlines()
    overdue, due_today, pending = [], [], []

    section = ""
    for line in lines:
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        if set(cells[0]) <= set("-: ") or "状态" in line:
            continue

        status_cell = next((c for c in cells if "✅" in c or "⏳" in c or "❌" in c), "")
        if not status_cell:
            continue
        if "✅" in status_cell:
            continue

        # 找同一行里最合理的日期（跳过纯"第 N 周"这类）
        candidate = None
        for c in cells:
            d = parse_md_date(c)
            if d:
                candidate = d
                break

        label = cells[1] if len(cells) > 1 else cells[0]
        short = f"[{section}] {label} | 状态: {status_cell}"

        if candidate is None:
            pending.append(short)
        elif candidate < TODAY:
            overdue.append(f"{short} | 应做: {candidate.isoformat()}")
        elif candidate == TODAY:
            due_today.append(f"{short} | 今天到期")
        else:
            pending.append(f"{short} | {candidate.isoformat()}")

    print(f"=== 台账对账（今天 {TODAY.isoformat()}）===")
    print(f"\n❌ 逾期未做（{len(overdue)} 项）")
    for x in overdue:
        print("   -", x)
    print(f"\n⏰ 今天到期（{len(due_today)} 项）")
    for x in due_today:
        print("   -", x)
    print(f"\n⏳ 未到期（{len(pending)} 项，仅列前 8 条）")
    for x in pending[:8]:
        print("   -", x)

    action = len(overdue) + len(due_today)
    print(f"\n>>> 需要今天处理：{action} 项")
    return 1 if action else 0


if __name__ == "__main__":
    sys.exit(main())
