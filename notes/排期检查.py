# -*- coding: utf-8 -*-
"""排期检查（2026-12-31 建立，防排漏强制工具）

用法（在仓库根目录）：
  E:/python/BT/python.exe notes/排期检查.py             # 完整检查
  E:/python/BT/python.exe notes/排期检查.py --brief     # 只输出结论
  E:/python/BT/python.exe notes/排期检查.py --done <id> --evidence "<证据>"  # 标记完成再检查

规则：
  1. 本周要求里的每一类，条目数量必须够；
  2. 已完成条目必须有证据；待做条目不能有证据；
  3. 读代码只允许排在周三/周六；巩固日只允许周末；
     周日复盘/需求拆解/阶段小测只允许排在周日；
  4. 全部通过才输出固定句「课程流程无缺失 正在按顺序教学新内容」，退出码 0；
     任何一项缺失/违规 -> 退出码 1，不输出该句。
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


def check(data):
    errors = []
    week = data.get('当前周', {})
    start = datetime.date.fromisoformat(week.get('开始', '2000-01-01'))
    end = datetime.date.fromisoformat(week.get('结束', '2000-01-01'))
    items = data.get('条目', [])
    req = data.get('本周要求', {})

    ids = set()
    for it in items:
        iid = it.get('id', '')
        if not iid or iid in ids:
            errors.append('条目 id 缺失或重复：%r' % iid)
        ids.add(iid)
        typ = it.get('类型', '')
        st = it.get('状态', '')
        ev = (it.get('证据') or '').strip()
        if st not in ('已完成', '待做'):
            errors.append('%s 状态非法：%r' % (iid, st))
        if st == '已完成' and not ev:
            errors.append('%s 标为已完成但没有证据' % iid)
        if st == '待做' and ev:
            errors.append('%s 标为待做却带了证据' % iid)
        try:
            d = datetime.date.fromisoformat(it.get('计划日期', ''))
        except ValueError:
            errors.append('%s 计划日期非法：%r' % (iid, it.get('计划日期')))
            continue
        if d < start or d > end:
            errors.append('%s 日期 %s 超出本周区间 %s~%s' % (iid, d, start, end))
        if typ == '读代码' and d.weekday() not in (2, 5):
            errors.append('%s 读代码排在%s(%s)，只允许周三/周六' % (iid, d, WEEKDAY_CN[d.weekday()]))
        if typ == '巩固日' and d.weekday() not in (5, 6):
            errors.append('%s 巩固日排在%s(%s)，只允许周末' % (iid, d, WEEKDAY_CN[d.weekday()]))
        if typ in ('周日复盘', '需求拆解', '阶段小测') and d.weekday() != 6:
            errors.append('%s %s 排在%s(%s)，必须排在周日' % (iid, typ, d, WEEKDAY_CN[d.weekday()]))

    # 数量要求
    for typ, need in req.items():
        have = len([x for x in items if x.get('类型') == typ])
        if have < int(need):
            errors.append('类型「%s」缺：要求 %s 条，台账只有 %s 条' % (typ, need, have))

    # 新知识课编号 1..N 不重不漏
    need_lessons = int(req.get('新知识课', 0))
    for n in range(1, need_lessons + 1):
        if not any(('课%d' % n) in (x.get('名称') or '') for x in items if x.get('类型') == '新知识课'):
            errors.append('新知识课缺：课%d' % n)

    return errors


def main():
    # --done <id> --evidence "<text>"
    if '--done' in sys.argv:
        idx = sys.argv.index('--done')
        if idx + 1 >= len(sys.argv):
            print('用法：--done <id> --evidence "<证据>"')
            sys.exit(1)
        target = sys.argv[idx + 1]
        ev = ''
        if '--evidence' in sys.argv:
            ei = sys.argv.index('--evidence')
            if ei + 1 < len(sys.argv):
                ev = sys.argv[ei + 1].strip()
        data = load()
        hit = False
        for it in data.get('条目', []):
            if it.get('id') == target:
                if not ev:
                    print('错误：标记完成必须同时给 --evidence "<证据>"')
                    sys.exit(1)
                it['状态'] = '已完成'
                it['证据'] = ev
                hit = True
        if not hit:
            print('找不到条目 id：', target)
            sys.exit(1)
        save(data)
        print('已标记完成：', target)

    data = load()
    week = data.get('当前周', {})
    items = data.get('条目', [])
    req = data.get('本周要求', {})
    errors = check(data)

    if BRIEF:
        if errors:
            print('排期检查未通过（%d 处）：' % len(errors))
            for e in errors:
                print('  ✗', e)
            sys.exit(1)
        pending = sorted([x for x in items if x.get('状态') == '待做'], key=lambda x: x.get('计划日期', ''))
        nxt = pending[0] if pending else None
        print('第 %s 周 · %s ｜ 共 %d 项，已完成 %d，待做 %d' % (
            week.get('周次'), week.get('名称'), len(items),
            len(items) - len(pending), len(pending)))
        if nxt:
            print('下一项：%s %s（%s）' % (nxt.get('计划日期'), nxt.get('名称'), nxt.get('类型')))
        print(PASS_LINE)
        sys.exit(0)

    print('=' * 62)
    print('排期检查 · 第 %s 周「%s」 %s ~ %s' % (
        week.get('周次'), week.get('名称'), week.get('开始'), week.get('结束')))
    print('=' * 62)
    cur = None
    type_order = list(req.keys())
    def _sort_key(x):
        t = x.get('类型', '')
        return (type_order.index(t) if t in type_order else 99, x.get('计划日期', ''))
    for it in sorted(items, key=_sort_key):
        typ = it.get('类型')
        if typ != cur:
            cur = typ
            print('【%s】要求 %s 项' % (typ, req.get(typ, '-')))
        d = it.get('计划日期', '')
        try:
            wd = WEEKDAY_CN[datetime.date.fromisoformat(d).weekday()]
        except ValueError:
            wd = '?'
        mark = '✓' if it.get('状态') == '已完成' else '·'
        print('  %s %s(%s) %s | %s' % (mark, d, wd, it.get('名称'), it.get('状态')))
        if it.get('证据'):
            print('      证据：', it.get('证据'))
    print('-' * 62)
    done_n = len([x for x in items if x.get('状态') == '已完成'])
    print('合计 %d 项：已完成 %d / 待做 %d' % (len(items), done_n, len(items) - done_n))
    pending = sorted([x for x in items if x.get('状态') == '待做'], key=lambda x: x.get('计划日期', ''))
    if pending:
        print('下一项：%s %s（%s）' % (pending[0].get('计划日期'), pending[0].get('名称'), pending[0].get('类型')))
    if week.get('兜底补课'):
        print('兜底补课：', '、'.join(week.get('兜底补课')))
    if errors:
        print('-' * 62)
        print('排期检查未通过（%d 处）：' % len(errors))
        for e in errors:
            print('  ✗', e)
        sys.exit(1)
    print('-' * 62)
    print(PASS_LINE)
    sys.exit(0)


if __name__ == '__main__':
    main()
