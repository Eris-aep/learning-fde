# -*- coding: utf-8 -*-
"""排期检查（2026-12-31 建立，防排漏强制工具；含容错）

用法（在仓库根目录）：
  E:/python/BT/python.exe notes/排期检查.py             # 完整检查
  E:/python/BT/python.exe notes/排期检查.py --brief     # 只输出结论
  E:/python/BT/python.exe notes/排期检查.py --done <id> --evidence "<证据>" [--date YYYY-MM-DD]

判定分两级（容错规则）：
  - 错误（阻断）：缺条目、缺类型数量、缺课编号、状态非法、已完成没证据、待做却带证据；
    有错误 -> 退出码 1，不输出通过句，不许出题。
  - 提醒（不阻断）：计划日期晚了/超出本周区间、读代码不在周三周六、巩固日不在周末、
    复盘/需求拆解/小测不在周日、待做已逾期；只提示，不影响通过。
  全部只有提醒或没有问题时，输出固定句「课程流程无缺失 正在按顺序教学新内容」，退出码 0。
"""
import io
import json
import os
import sys
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, '排期台账.json')
BRIEF = '--brief' in sys.argv
PASS_LINE = '课程流程无缺失 正在按顺序教学新内容'
WEEKDAY_CN = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']


def load():
    return json.load(io.open(PATH, encoding='utf-8'))


def save(data):
    io.open(PATH, 'w', encoding='utf-8').write(
        json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def parse_date(s):
    try:
        return datetime.date.fromisoformat(s or '')
    except ValueError:
        return None


def check(data, today):
    errors = []
    warnings = []
    week = data.get('当前周', {})
    start = parse_date(week.get('开始', ''))
    end = parse_date(week.get('结束', ''))
    fallback = [parse_date(x) for x in week.get('兜底补课', []) if parse_date(x)]
    items = data.get('条目', [])
    req = data.get('本周要求', {})

    ids = set()
    for it in items:
        iid = it.get('id', '')
        typ = it.get('类型', '')
        st = it.get('状态', '')
        ev = (it.get('证据') or '').strip()
        if not iid or iid in ids:
            errors.append('条目 id 缺失或重复：%r' % iid)
        ids.add(iid)
        if st not in ('已完成', '待做'):
            errors.append('%s 状态非法：%r' % (iid, st))
        if st == '已完成' and not ev:
            errors.append('%s 标为已完成但没有证据' % iid)
        if st == '待做' and ev:
            errors.append('%s 标为待做却带了证据' % iid)

        d = parse_date(it.get('计划日期', ''))
        if d is None:
            errors.append('%s 计划日期非法：%r' % (iid, it.get('计划日期')))
            continue
        if start and end and (d < start or d > end):
            if d in fallback:
                warnings.append('%s 计划日期 %s 在兜底补课日，算顺延' % (iid, d))
            else:
                warnings.append('%s 计划日期 %s 超出本周区间 %s~%s（顺延不阻断）' % (iid, d, start, end))
        if typ == '读代码' and d.weekday() not in (2, 5):
            warnings.append('%s 读代码排在%s(%s)，标准是周三/周六（顺延不阻断）' % (
                iid, d, WEEKDAY_CN[d.weekday()]))
        if typ == '巩固日' and d.weekday() not in (5, 6):
            warnings.append('%s 巩固日排在%s(%s)，标准是周末（顺延不阻断）' % (
                iid, d, WEEKDAY_CN[d.weekday()]))
        if typ in ('周日复盘', '需求拆解', '阶段小测') and d.weekday() != 6:
            warnings.append('%s %s 排在%s(%s)，标准是周日（顺延不阻断）' % (
                iid, typ, d, WEEKDAY_CN[d.weekday()]))
        if st == '待做' and d < today:
            warnings.append('%s 计划 %s 已过期 %d 天，待做可顺延（不阻断）' % (
                iid, d, (today - d).days))
        actual = parse_date(it.get('实际日期', ''))
        if st == '已完成' and actual is None and it.get('计划日期'):
            pass  # 旧记录未填实际日期，不强制

    for typ, need in req.items():
        have = len([x for x in items if x.get('类型') == typ])
        if have < int(need):
            errors.append('类型「%s」缺：要求 %s 条，台账只有 %s 条' % (typ, need, have))

    need_lessons = int(req.get('新知识课', 0))
    for n in range(1, need_lessons + 1):
        if not any(('课%d' % n) in (x.get('名称') or '') for x in items if x.get('类型') == '新知识课'):
            errors.append('新知识课缺：课%d' % n)

    pending = [x for x in items if x.get('状态') == '待做']
    if end and today > end and pending:
        warnings.append('本周计划结束日 %s 已过，还有 %d 项待做：进入兜底补课 %s' % (
            end, len(pending), '、'.join(week.get('兜底补课', [])) or '（未设）'))
    if end and today > end and not pending and items:
        warnings.append('本周条目已全部完成，请更新排期台账到下一周')
    return errors, warnings


def main():
    today = datetime.date.today()

    if '--done' in sys.argv:
        idx = sys.argv.index('--done')
        if idx + 1 >= len(sys.argv):
            print('用法：--done <id> --evidence "<证据>" [--date YYYY-MM-DD]')
            sys.exit(1)
        target = sys.argv[idx + 1]
        ev = ''
        if '--evidence' in sys.argv:
            ei = sys.argv.index('--evidence')
            if ei + 1 < len(sys.argv):
                ev = sys.argv[ei + 1].strip()
        actual = today.isoformat()
        if '--date' in sys.argv:
            di = sys.argv.index('--date')
            if di + 1 < len(sys.argv):
                actual = sys.argv[di + 1].strip()
        if parse_date(actual) is None:
            print('错误：--date 格式应为 YYYY-MM-DD')
            sys.exit(1)
        data = load()
        hit = False
        for it in data.get('条目', []):
            if it.get('id') == target:
                if not ev:
                    print('错误：标记完成必须同时给 --evidence "<证据>"')
                    sys.exit(1)
                it['状态'] = '已完成'
                it['证据'] = ev
                it['实际日期'] = actual
                hit = True
        if not hit:
            print('找不到条目 id：', target)
            sys.exit(1)
        save(data)
        print('已标记完成：', target, '（实际日期', actual, '）')

    data = load()
    week = data.get('当前周', {})
    items = data.get('条目', [])
    req = data.get('本周要求', {})
    errors, warnings = check(data, today)

    pending = sorted([x for x in items if x.get('状态') == '待做'],
                     key=lambda x: x.get('计划日期', ''))
    nxt = pending[0] if pending else None

    if BRIEF:
        if errors:
            print('排期检查未通过（%d 处缺漏）：' % len(errors))
            for e in errors:
                print('  ✗', e)
            sys.exit(1)
        print('第 %s 周 · %s ｜ 共 %d 项，已完成 %d，待做 %d' % (
            week.get('周次'), week.get('名称'), len(items),
            len(items) - len(pending), len(pending)))
        if warnings:
            print('提醒（%d 条，不阻断）：' % len(warnings))
            for w in warnings:
                print('  -', w)
        if nxt:
            print('下一项：%s %s（%s）' % (nxt.get('计划日期'), nxt.get('名称'), nxt.get('类型')))
        print(PASS_LINE)
        sys.exit(0)

    print('=' * 62)
    print('排期检查 · 第 %s 周「%s」 %s ~ %s ｜ 今天 %s' % (
        week.get('周次'), week.get('名称'), week.get('开始'), week.get('结束'), today))
    print('=' * 62)
    type_order = list(req.keys())
    def _sort_key(x):
        t = x.get('类型', '')
        return (type_order.index(t) if t in type_order else 99, x.get('计划日期', ''))
    cur = None
    for it in sorted(items, key=_sort_key):
        typ = it.get('类型')
        if typ != cur:
            cur = typ
            print('【%s】要求 %s 项' % (typ, req.get(typ, '-')))
        d = it.get('计划日期', '')
        dt = parse_date(d)
        wd = WEEKDAY_CN[dt.weekday()] if dt else '?'
        mark = '✓' if it.get('状态') == '已完成' else '·'
        extra = ''
        if it.get('实际日期'):
            extra = ' ｜ 实际 ' + it.get('实际日期')
        print('  %s %s(%s) %s | %s%s' % (mark, d, wd, it.get('名称'), it.get('状态'), extra))
        if it.get('证据'):
            print('      证据：', it.get('证据'))
    print('-' * 62)
    done_n = len([x for x in items if x.get('状态') == '已完成'])
    print('合计 %d 项：已完成 %d / 待做 %d' % (len(items), done_n, len(items) - done_n))
    if nxt:
        print('下一项：%s %s（%s）' % (nxt.get('计划日期'), nxt.get('名称'), nxt.get('类型')))
    if week.get('兜底补课'):
        print('兜底补课：', '、'.join(week.get('兜底补课')))
    if warnings:
        print('-' * 62)
        print('提醒（%d 条，不阻断）：' % len(warnings))
        for w in warnings:
            print('  -', w)
    if errors:
        print('-' * 62)
        print('排期检查未通过（%d 处缺漏）：' % len(errors))
        for e in errors:
            print('  ✗', e)
        sys.exit(1)
    print('-' * 62)
    print(PASS_LINE)
    sys.exit(0)


if __name__ == '__main__':
    main()
