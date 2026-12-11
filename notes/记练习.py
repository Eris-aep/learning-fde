# -*- coding: utf-8 -*-
"""
做题结果 → 脑图状态的直通管道。

用法（在仓库根目录执行）：
  python notes/记练习.py --list                              # 列出所有知识点名
  python notes/记练习.py --point "RAG" --result pass --note "12-12 独立做完 3 题，检索参数能自己调"
  python notes/记练习.py --point "fetch" --result partial --note "会发 GET，POST 的 body 还需要提示"
  python notes/记练习.py --point "部署上线" --result fail --note "端口没开没定位出来"
  python notes/记练习.py --point "RAG" --result pass --note "..." --dry-run   # 只预览不写

写完后自动：
  1) 追加到 notes/练习记录.json（保留全部历史）
  2) 运行 notes/进度自动采集.py，刷新 进度台账.json/.js（总览与脑图立即生效）
"""
import io, os, re, sys, json, argparse, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEDGER_JSON = os.path.join(HERE, '练习记录.json')
MAP_HTML = os.path.join(HERE, '知识点脑图.html')


def load_topics():
    """从脑图 HTML 读出所有知识点的 n 与当前 s。"""
    html = io.open(MAP_HTML, encoding='utf-8').read()
    m = re.search(r'const TOPICS\s*=\s*\[(.*?)\n\];', html, re.S)
    if not m:
        return []
    block = m.group(1)
    # 每个对象以 {n:" 开头
    items = []
    for obj in re.findall(r'\{n:"([^"]+)".*? s:"(done|partial|ongoing|todo)"', block, re.S):
        items.append({'n': obj[0], 's': obj[1]})
    return items


def resolve_point(name, topics):
    """精确匹配 → 忽略大小写包含匹配。返回唯一命中或候选列表。"""
    exact = [t for t in topics if t['n'] == name]
    if exact:
        return exact[0], None
    low = name.lower()
    cands = [t for t in topics if low in t['n'].lower()]
    if len(cands) == 1:
        return cands[0], None
    return None, [c['n'] for c in cands]


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--point', help='知识点名，须与脑图 n 字段一致或为其子串')
    ap.add_argument('--result', choices=['pass', 'partial', 'fail'], help='pass=做对 / partial=部分对 / fail=做错')
    ap.add_argument('--note', default='', help='证据说明：做了什么、卡在哪、实跑结果')
    ap.add_argument('--date', default=datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))
    ap.add_argument('--list', action='store_true', help='列出所有知识点及当前状态')
    ap.add_argument('--dry-run', action='store_true', help='只预览，不写文件')
    a = ap.parse_args()

    topics = load_topics()
    if a.list:
        print('共 %d 个知识点：' % len(topics))
        for t in topics:
            print('  [%s] %s' % (t['s'], t['n']))
        return

    if not a.point or not a.result:
        ap.print_help()
        print('\n至少需要 --point 和 --result')
        return

    hit, cands = resolve_point(a.point, topics)
    if not hit:
        print('未找到唯一知识点：%r' % a.point)
        if cands:
            print('候选：')
            for c in cands:
                print('  -', c)
        else:
            print('没有任何匹配。用 --list 查看全部名称。')
        sys.exit(2)

    data = json.load(io.open(LEDGER_JSON, encoding='utf-8'))
    data.setdefault('记录', []).append({
        '日期': a.date, '知识点': hit['n'], '结果': a.result,
        '原状态': hit['s'], '证据': a.note,
    })
    print('准备写入：%s | %s | %s → %s' % (
        a.date, hit['n'], hit['s'],
        'done' if a.result == 'pass' else 'partial'))
    if a.note:
        print('  证据：' + a.note)

    if a.dry_run:
        print('dry-run：未写文件')
        return

    io.open(LEDGER_JSON, 'w', encoding='utf-8').write(
        json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('已追加到 练习记录.json，共 %d 条' % len(data['记录']))

    # 立即刷新台账（总览与脑图共用）
    py = sys.executable
    r = subprocess.run([py, os.path.join(HERE, '进度自动采集.py')], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8')
    print(r.stdout.strip() or r.stderr.strip())
    print('完成：总览与脑图已采用新状态')


if __name__ == '__main__':
    main()
