# -*- coding: utf-8 -*-
"""
进度自动采集器 —— 全自动，无需人工填写。
数据来源全部是真实文件：git log、知识点脑图.html、news/data.js、书籍知识库.html。
产出：
  1) 进度台账.json  —— 更新 git 快照 + 站点统计 + 三模块快照，并自动补关键事件
  2) 进度台账.js    —— 由 JSON 生成，供总览.html 与 知识点脑图.html 共同读取

调用方式（任一对话完成任务后由 git 钩子 / 定时任务自动调用）：
  python notes/进度自动采集.py
也可手动运行验证：python notes/进度自动采集.py --dry-run（只打印，不写文件）
"""
import io, os, re, json, subprocess, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEDGER = os.path.join(HERE, '进度台账.json')
LEDGER_JS = os.path.join(HERE, '进度台账.js')
DRY = '--dry-run' in sys.argv


def read(path):
    return io.open(path, encoding='utf-8').read()


def git(*args):
    """在仓库根执行 git 命令，返回 stdout；失败返回空串。"""
    try:
        return subprocess.check_output(['git'] + list(args), cwd=ROOT,
                                       stderr=subprocess.DEVNULL).decode('utf-8', 'replace').strip()
    except Exception:
        return ''


def load_practice():
    """读 notes/练习记录.json，返回 {知识点名: {s, ev, date, note}}。
    同一知识点多次记录时，按出现顺序取最后一条（最新）。
    pass 达成后，若后续没有更晚的记录，不再被降级。"""
    path = os.path.join(HERE, '练习记录.json')
    if not os.path.isfile(path):
        return {}
    try:
        data = json.load(io.open(path, encoding='utf-8'))
    except Exception:
        return {}
    out = {}
    for r in data.get('记录', []):
        n = r.get('知识点', '').strip()
        if not n:
            continue
        res = r.get('结果', '')
        s = 'done' if res == 'pass' else 'partial'
        ev = (r.get('证据') or '').strip()
        d_raw = r.get('日期', '') or ''
        d_short = d_raw[:10] if re.match(r'20\d\d-\d\d-\d\d', d_raw) else ''
        out[n] = {'s': s, 'ev': ev, 'date': d_raw, 'fd': d_short if s == 'done' else ''}
    return out


def count_states():
    """从脑图 TOPICS 里统计各状态数量 —— 与脑图显示完全一致。"""
    html = read(os.path.join(HERE, '知识点脑图.html'))
    # 只截取 TOPICS 数组区间，避免误统计说明文字
    m = re.search(r'const TOPICS\s*=\s*\[(.*?)\n\];', html, re.S)
    block = m.group(1) if m else ''
    states = re.findall(r'\bs:"(done|partial|ongoing|todo)"', block)
    # 应用练习记录覆盖：有做题记录的知识点，以记录为准
    prac = load_practice()
    if prac:
        for name, ov in prac.items():
            # 精确定位该知识点在 block 中的 s 值并替换（用于统计）
            pat = re.compile(r'(\{n:"' + re.escape(name) + r'"[^}]*?\bs:")(done|partial|ongoing|todo)(")')
            block = pat.sub(lambda m: m.group(1) + ov['s'] + m.group(3), block, count=1)
        states = re.findall(r'\bs:"(done|partial|ongoing|todo)"', block)
    return {
        '知识点总数': len(states),
        '已跑通': states.count('done'),
        '待巩固': states.count('partial'),
        '进行中': states.count('ongoing'),
        '未学': states.count('todo'),
    }


def news_snapshot():
    """从 news/data.js 读新闻条数、最新日期与最近 3 条标题。"""
    path = os.path.join(HERE, 'news', 'data.js')
    if not os.path.isfile(path):
        return {'条目数': 0, '最新日期': '—', '最近标题': []}
    text = read(path)
    dates = re.findall(r'"date":\s*"(\d{4}-\d{2}-\d{2})"', text)
    titles = re.findall(r'"title":\s*"([^"]+)"', text)
    return {
        '条目数': max(len(dates), len(titles)),
        '最新日期': max(dates) if dates else '—',
        '最近标题': titles[:3],
    }


def books_snapshot():
    """从 books/数据.js 统计书籍数、知识点数、可信度分档。
    数据已外置（与页面同源），不再解析 HTML，避免统计与页面脱节。"""
    path = os.path.join(HERE, 'books', '数据.js')
    if not os.path.isfile(path):
        return {'书籍数': 0, '知识点数': 0, '可信度档': 3}
    text = read(path)
    def arr_len(name):
        m = re.search(r'const ' + name + r'\s*=\s*\[(.*?)\n\];', text, re.S)
        if not m:
            return 0
        return len(re.findall(r'\{[^}]*\}', m.group(1), re.S))
    exact = len(re.findall(r"ver:'exact'", text))
    return {'书籍数': arr_len('BOOKS'), '知识点数': arr_len('POINTS'), '可信度档': 3, '精确出处条数': exact}


def collect():
    """从真实来源采集，返回要写回台账的字段。"""
    head = git('log', '-1', '--format=%h')
    head_date = git('log', '-1', '--format=%ad', '--date=short')
    head_msg = git('log', '-1', '--format=%s')
    now = datetime.datetime.now()
    today = now.date().isoformat()
    now_str = now.strftime('%Y-%m-%d %H:%M')   # 精确到分钟

    states = count_states()
    news = news_snapshot()
    books = books_snapshot()

    stats = dict(states)
    stats.update({'新闻条目': news['条目数'], '新闻最新日期': news['最新日期'],
                  '书籍数': books['书籍数'], '书籍知识点': books['知识点数'],
                  '采集时间': now_str})

    modules = {
        '知识点脑图': {'说明': '进度与知识点状态的权威来源', **states},
        '行业新闻库': {'说明': '每日 08:00 自动采集，只需读 data.js', **news},
        '书籍知识库': {'说明': '书籍与知识点的出处清单', **books},
    }
    return {
        'HEAD': head, 'HEAD日期': head_date, 'HEAD说明': head_msg,
        'today': today, 'now': now_str, 'stats': stats, 'modules': modules,
    }


def write_ledger(data):
    ledger = json.load(io.open(LEDGER, encoding='utf-8'))

    # 版本递增、更新时间刷新
    ledger['版本'] = ledger.get('版本', 1) + 1
    ledger['最后更新'] = data['today']
    ledger['最后采集时刻'] = data['now']   # 精确到分钟
    ledger['最后更新人'] = '进度自动采集.py（全自动，无需人工填写）'

    # git 快照
    g = ledger.setdefault('git', {})
    old_head = g.get('HEAD', '')
    g['HEAD'] = data['HEAD']
    g['HEAD日期'] = data['HEAD日期']
    g['HEAD说明'] = data['HEAD说明']

    # 自动补关键事件：仅当 HEAD 真的变了，且不是台账自身维护提交
    skip_words = ('进度台账', '完善台账协议')
    if data['HEAD'] and data['HEAD'] != old_head and not any(w in data['HEAD说明'] for w in skip_words):
        ledger.setdefault('关键事件', []).append({
            '日期': data['today'], '时刻': data['now'], '类型': '自动采集',
            '内容': '检测到新提交：' + data['HEAD说明'][:60],
            '证据': data['HEAD'],
        })

    # 站点统计 + 三模块快照（新对话读这一处即可覆盖三个模块）
    ledger['站点统计'] = data['stats']
    ledger['模块快照'] = data['modules']

    # 新对话读取范围：三文档 + 三模块
    ledger['新对话必读'] = [
        '资料库三文档：00_交接文档、FDE前沿部署工程师_学习计划、FDE_每日学习日程',
        '本台账 进度台账.json（进度与三模块快照）',
        '总览.html 涉及的三个模块：知识点脑图.html、news/新闻库.html、books/书籍知识库.html',
    ]

    io.open(LEDGER, 'w', encoding='utf-8').write(
        json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')

    # 同步生成脑图与总览共用的 JS
    # 生成 练习记录.js（脑图渲染时覆盖用）
    prac = load_practice()
    pjs = '/* 由 进度自动采集.py 从 练习记录.json 生成，勿手改 */\n'
    pjs += 'const PRACTICE = ' + json.dumps(prac, ensure_ascii=False, indent=1) + ';\n'
    io.open(os.path.join(HERE, '练习记录.js'), 'w', encoding='utf-8').write(pjs)

    js = '/* 由 进度自动采集.py 自动生成，勿手改；总览.html 与 知识点脑图.html 共用 */\n'
    js += 'const PROGRESS = ' + json.dumps(ledger, ensure_ascii=False, indent=2) + ';\n'
    io.open(LEDGER_JS, 'w', encoding='utf-8').write(js)
    return ledger['版本']


def sync_news_first():
    """先跑一次 news/sync.py，保证 data.js 与 INDEX.md 一致，
    避免新闻任务刚追加、进度采集却读到旧 data.js 造成统计滞后。"""
    script = os.path.join(HERE, 'news', 'sync.py')
    if not os.path.isfile(script):
        return
    try:
        subprocess.run([sys.executable, script], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    except Exception:
        pass   # 同步失败不阻断进度采集


def main():
    sync_news_first()
    data = collect()
    print('采集完成 | HEAD', data['HEAD'], data['HEAD日期'])
    print('知识点', data['stats']['知识点总数'], '| 已跑通', data['stats']['已跑通'],
          '| 未学', data['stats']['未学'])
    print('新闻', data['stats']['新闻条目'], '| 书籍', data['stats']['书籍数'],
          '| 书籍知识点', data['stats']['书籍知识点'])
    if DRY:
        print('dry-run：未写文件')
        return
    ver = write_ledger(data)
    print('台账已写回，版本', ver, '| 总览与脑图读取源已刷新')


if __name__ == '__main__':
    main()
