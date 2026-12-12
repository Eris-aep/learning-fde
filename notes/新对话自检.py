# -*- coding: utf-8 -*-
"""
新对话启动自检 —— 一条命令证明「新对话能拿到哪些信息、是否一致」。

用法（在仓库根目录）：
  E:/python/BT/python.exe notes/新对话自检.py
  E:/python/BT/python.exe notes/新对话自检.py --brief     # 只看结论

输出四块：
  [1] 进度源：台账核心字段 + 总进度双口径
  [2] 三模块：知识点 / 新闻 / 书籍 的数字，并核对与源文件一致
  [3] git 校验：台账 HEAD 与实际 git log 是否一致，差几个提交
  [4] 文档可达性：三份资料库文档的本地导出是否存在（云端需 library 工具读取）

退出码：0=全部一致；1=发现不一致（见输出）。
"""
import io, os, re, sys, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BRIEF = '--brief' in sys.argv
problems = []
warnings = []


def read(p):
    return io.open(p, encoding='utf-8').read()


def git(*a):
    try:
        return subprocess.check_output(['git'] + list(a), cwd=ROOT,
                                       stderr=subprocess.DEVNULL).decode('utf-8', 'replace').strip()
    except Exception:
        return ''


def parse_topics():
    html = read(os.path.join(HERE, '知识点脑图.html'))
    m = re.search(r'const TOPICS\s*=\s*\[(.*?)\n\];', html, re.S)
    block = m.group(1) if m else ''
    rows = []
    for o in re.split(r'(?=\{n:")', block):
        nm = re.search(r'\{n:"([^"]+)"', o)
        if not nm:
            continue
        st = re.search(r'\bs:"(done|partial|ongoing|todo)"', o)
        wt = re.search(r'\bw:(\d)', o)
        dm = re.search(r'\bdom:"([^"]+)"', o)
        rows.append({'n': nm.group(1), 's': st.group(1) if st else 'todo',
                     'w': int(wt.group(1)) if wt else 3, 'dom': dm.group(1) if dm else ''})
    return rows


def main():
    ledger = json.load(io.open(os.path.join(HERE, '进度台账.json'), encoding='utf-8'))
    topics = parse_topics()
    st = ledger.get('站点统计', {})
    zp = ledger.get('总进度', {})

    # ---------- [1] 进度源 ----------
    print('=' * 62)
    print('[1] 进度源 notes/进度台账.json')
    print('=' * 62)
    loc = ledger.get('当前位置', {})
    print('  版本        :', ledger.get('版本'), '| 采集时刻', ledger.get('最后采集时刻'))
    print('  阶段        :', loc.get('阶段'), '/', loc.get('周次'))
    print('  一句话      :', loc.get('一句话'))
    print('  下一步      :', loc.get('下一步'))
    main_p = zp.get('主口径_按权重', {})
    alt_p = zp.get('辅口径_按条数', {})
    print('  总进度(权重):', str(main_p.get('完成率')) + '%',
          '(%s/%s)' % (main_p.get('已完成权重'), main_p.get('总权重')))
    print('  总进度(条数):', str(alt_p.get('完成率')) + '%',
          '(%s/%s)' % (alt_p.get('已跑通'), alt_p.get('总数')))
    print('  本周期任务  :')
    for t in ledger.get('本周期任务', []):
        print('    -', t.get('任务'), '|', t.get('状态'), '| 截止', t.get('截止'))

    # ---------- [2] 三模块一致性 ----------
    print('\n' + '=' * 62)
    print('[2] 三模块数字（与源文件核对）')
    print('=' * 62)

    # 知识点：以 TOPICS 实算为准
    done = [t for t in topics if t['s'] == 'done']
    wip = [t for t in topics if t['s'] in ('partial', 'ongoing')]
    todo = [t for t in topics if t['s'] == 'todo']
    print('  知识点 : 总数 %d | 已跑通 %d | 待巩固+进行中 %d | 未学 %d'
          % (len(topics), len(done), len(wip), len(todo)))
    if not (st.get('知识点总数') == len(topics) == len(done) + len(wip) + len(todo)):
        problems.append('知识点数字不自洽：台账 %s / 实算 %d' % (st.get('知识点总数'), len(topics)))
    if st.get('已跑通') != len(done):
        problems.append('已跑通数不一致：台账 %s / TOPICS 实算 %d' % (st.get('已跑通'), len(done)))

    # 新闻
    news_path = os.path.join(HERE, 'news', 'data.js')
    n_real = 0
    if os.path.isfile(news_path):
        txt = read(news_path)
        n_real = len(re.findall(r'"title":', txt))
    idx_path = os.path.join(HERE, 'news', 'INDEX.md')
    n_idx = 0
    if os.path.isfile(idx_path):
        n_idx = len([l for l in read(idx_path).splitlines() if l.startswith('| 2026-')])
    print('  新闻   : data.js %d 条 | INDEX.md %d 行 | 台账记录 %s'
          % (n_real, n_idx, st.get('新闻条目')))
    if not (n_real == n_idx == st.get('新闻条目')):
        problems.append('新闻条数不一致：data.js %d / INDEX %d / 台账 %s'
                        % (n_real, n_idx, st.get('新闻条目')))

    # 书籍
    bk_path = os.path.join(HERE, 'books', '数据.js')
    nb = np_ = 0
    if os.path.isfile(bk_path):
        bk = read(bk_path)
        def al(nm):
            m = re.search(r'const ' + nm + r'\s*=\s*\[(.*?)\n\];', bk, re.S)
            return len(re.findall(r'\{[^}]*\}', m.group(1), re.S)) if m else 0
        nb, np_ = al('BOOKS'), al('POINTS')
    print('  书籍   : %d 本 / %d 条知识点 | 台账记录 %s / %s'
          % (nb, np_, st.get('书籍数'), st.get('书籍知识点')))
    if not (nb == st.get('书籍数') and np_ == st.get('书籍知识点')):
        problems.append('书籍数字不一致：数据.js %d/%d / 台账 %s/%s'
                        % (nb, np_, st.get('书籍数'), st.get('书籍知识点')))

    # ---------- [3] git 校验 ----------
    print('\n' + '=' * 62)
    print('[3] git 校验')
    print('=' * 62)
    head_real = git('log', '-1', '--format=%h')
    head_date = git('log', '-1', '--format=%ad', '--date=format:%Y-%m-%d %H:%M')
    head_lg = ledger.get('git', {}).get('HEAD', '')
    print('  实际 HEAD :', head_real, '|', head_date)
    print('  台账 HEAD :', head_lg)
    if head_real and head_real != head_lg:
        # 差几个提交
        cnt = git('rev-list', '--count', '%s..%s' % (head_lg, head_real)) if head_lg else '?'
        print('  差异      : 台账落后 %s 个提交（若均为自动同步提交属正常）' % cnt)
        if cnt not in ('0', '?', ''):
            try:
                if int(cnt) > 3:
                    problems.append('台账 HEAD 落后 %s 个提交，建议重跑 进度自动采集.py' % cnt)
            except ValueError:
                pass

    # ---------- [4] 文档可达性 ----------
    print('\n' + '=' * 62)
    print('[4] 资料库三文档')
    print('=' * 62)
    print('  三份文档在云端资料库，必须用 library 工具读取；本地导出仅供参考，过期则不可用：')
    DOC_IDS = {
        '00_交接文档':    ('J3pFEPKTHI0kCGMaDiz8HG', ['00_交接文档', '交接文档']),
        '学习计划':       ('XjiQdrOLXUO5qX2ru6AJb4', ['学习计划']),
        '每日学习日程':   ('I72BmZXO0lyWGpdm7tWtCE', ['每日学习日程']),
    }
    # 各文档的“最新版本标记”：本地副本必须含这些字样才算未过期
    FRESH_MARK = {
        '00_交接文档': '跨对话进度同步协议',
        '学习计划': '部署时点修正',
        '每日学习日程': '第 11 周部署演练',
    }
    search_dirs = []
    for d in [ROOT, os.path.join(ROOT, '..'), 'E:/workbbudy/系统缓存目录/2026-11-02-16-23-44']:
        if os.path.isdir(d):
            search_dirs.append(d)
            try:
                for sub in os.listdir(d):
                    sp = os.path.join(d, sub)
                    if os.path.isdir(sp) and sub.startswith('资料库导出'):
                        search_dirs.append(sp)
            except Exception:
                pass
    for label, (nid, keys) in DOC_IDS.items():
        found = None
        for d in search_dirs:
            try:
                for fn in os.listdir(d):
                    if fn.endswith('.md') and any(k in fn for k in keys):
                        cand = os.path.join(d, fn)
                        # 取最新的一个
                        if not found or os.path.getmtime(cand) > os.path.getmtime(found):
                            found = cand
            except Exception:
                pass
        link = 'https://www.workbuddy.cn/space/d/' + nid
        if not found:
            print('  %-12s 用 library 读云端：%s' % (label + ':', link))
            continue
        try:
            body = read(found)
        except Exception:
            body = ''
        fresh = FRESH_MARK[label] in body
        mt = subprocess.run(['stat', '-c', '%y', found], capture_output=True, text=True).stdout[:16]
        state = '最新' if fresh else '★已过期，禁止作为依据'
        print('  %-12s 本地 %s（%s）→ %s' % (label + ':', os.path.basename(found), mt, state))
        print('  %-12s 云端最新：%s' % ('', link))
        if not fresh:
            warnings.append('本地副本「%s」为旧版（缺「%s」），不要用它；以云端链接为准' % (label, FRESH_MARK[label]))

    # ---------- 结论 ----------
    print('\n' + '=' * 62)
    if warnings:
        print('提醒：%d 条（不影响数据一致性）' % len(warnings))
        for w in warnings:
            print('  !', w)
        print('-' * 62)
    if problems:
        print('结论：发现 %d 处数据不一致' % len(problems))
        for p in problems:
            print('  ✗', p)
        print('=' * 62)
        sys.exit(1)
    else:
        print('结论：数据全部一致 ✓  （进度源、三模块、git 校验通过）')
        print('=' * 62)
        sys.exit(0)


if __name__ == '__main__':
    main()
