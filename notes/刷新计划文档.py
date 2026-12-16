# -*- coding: utf-8 -*-
"""
刷新计划文档 —— 把「当前进度」自动写进三份计划文档（正本在桌面），并镜像到仓库。

正本目录（用户阅读）：C:/Users/Administrator/Desktop/计划/
  - 00_交接文档.md
  - FDE前沿部署工程师_学习计划.md
  - FDE_每日学习日程.md
仓库镜像（备份 + 版本历史）：notes/plan/（由本脚本单向复制，勿手改）

脚本只改文档里 <!-- AUTO:SYNC:START --> 与 <!-- AUTO:SYNC:END --> 之间的内容，
正文其余部分（人写的方法、章节）绝不触碰。数据来源：notes/进度台账.json + git log。

用法：
  python notes/刷新计划文档.py           刷新 + 镜像 + 自检（默认）
  python notes/刷新计划文档.py --check   只检查是否最新，不写任何文件（过期退出码 1）
"""
import io, os, re, sys, json, subprocess, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEDGER = os.path.join(HERE, '进度台账.json')
PLAN_DIR = os.environ.get('FDE_PLAN_DIR') or os.path.join(
    os.path.expanduser('~'), 'Desktop', '计划')
MIRROR = os.path.join(HERE, 'plan')
DOCS = ['00_交接文档.md', 'FDE前沿部署工程师_学习计划.md', 'FDE_每日学习日程.md']
START = '<!-- AUTO:SYNC:START -->'
END = '<!-- AUTO:SYNC:END -->'
CHECK_ONLY = '--check' in sys.argv


def read(p):
    return io.open(p, encoding='utf-8').read()


def write(p, text):
    io.open(p, 'w', encoding='utf-8', newline='\n').write(text)


def git(*args):
    try:
        return subprocess.check_output(
            ['git'] + list(args), cwd=ROOT, stderr=subprocess.DEVNULL
        ).decode('utf-8', 'replace').strip()
    except Exception:
        return ''


def code_head():
    """最近一次「非镜像自动同步」的提交号，避免镜像提交本身把 HEAD 顶旧。"""
    h = git('log', '-1', '--format=%h', '--', '.', ':(exclude)notes/plan')
    if h:
        return h
    return git('log', '-1', '--format=%h')


def load_ledger():
    return json.load(io.open(LEDGER, encoding='utf-8'))


def status_block(ledger):
    loc = ledger.get('当前位置', {})
    when = ledger.get('最后采集时刻') or ledger.get('最后更新') or '—'
    ver = ledger.get('版本', '?')
    head = code_head() or '—'
    pending = [
        '%s（截止 %s）' % (t.get('任务'), t.get('截止'))
        for t in ledger.get('本周期任务', [])
        if t.get('状态') not in ('已完成', '完成', 'done')
    ]
    lines = [
        START,
        '> 🤖 **自动同步**（%s）｜代码 HEAD `%s`｜台账 v%s｜数据源 `notes/进度台账.json`' % (when, head, ver),
        '>',
        '> - **位置**：%s — %s' % (loc.get('阶段', '—'), loc.get('周次', '—')),
        '> - **状态**：%s' % loc.get('一句话', '—'),
        '> - **下一步**：%s' % loc.get('下一步', '—'),
        '> - **待办**：%s' % ('；'.join(pending) if pending else '无'),
        END,
    ]
    return '\n'.join(lines)


def inject(text, block):
    """把 block 写入 START/END 之间；没有标记就插在一级标题之后。"""
    pat = re.compile(re.escape(START) + r'.*?' + re.escape(END), re.S)
    if pat.search(text):
        return pat.sub(lambda m: block, text, count=1)
    m = re.match(r'# .*\n', text)
    if m:
        rest = text[m.end():].lstrip('\n')
        return text[:m.end()] + '\n' + block + '\n\n' + rest
    return block + '\n\n' + text


def check_doc(name, ledger, block):
    """返回 (ok, 说明)。"""
    path = os.path.join(PLAN_DIR, name)
    if not os.path.isfile(path):
        return False, '正本缺失：%s' % path
    text = read(path)
    pat = re.compile(re.escape(START) + r'.*?' + re.escape(END), re.S)
    m = pat.search(text)
    if not m:
        return False, '缺少自动同步标记（需先跑一次刷新）'
    if m.group(0) != block:
        return False, '自动同步块已过期（台账/HEAD 变了），需刷新'
    mirror = os.path.join(MIRROR, name)
    if not os.path.isfile(mirror):
        return False, '仓库镜像缺失：notes/plan/%s' % name
    if read(mirror) != text:
        return False, '仓库镜像与正本不一致'
    return True, '最新'


def refresh():
    ledger = load_ledger()
    block = status_block(ledger)
    os.makedirs(PLAN_DIR, exist_ok=True)
    os.makedirs(MIRROR, exist_ok=True)
    changed = []
    for name in DOCS:
        path = os.path.join(PLAN_DIR, name)
        if not os.path.isfile(path):
            raise SystemExit('正本不存在，拒绝新建空文档：%s' % path)
        text = read(path)
        new = inject(text, block)
        if new != text:
            write(path, new)
            changed.append(name)
        shutil.copyfile(path, os.path.join(MIRROR, name))
    return ledger, block, changed


def main():
    ledger = load_ledger()
    block = status_block(ledger)
    if CHECK_ONLY:
        all_ok = True
        for name in DOCS:
            ok, msg = check_doc(name, ledger, block)
            print('%-28s %s' % (name, ('✓ ' + msg) if ok else ('✗ ' + msg)))
            all_ok = all_ok and ok
        print('计划文档目录：', PLAN_DIR)
        sys.exit(0 if all_ok else 1)

    ledger, block, changed = refresh()
    print('刷新完成：%s' % (('、'.join(changed)) if changed else '三份均已最新，无改动'))
    print('正本：%s' % PLAN_DIR)
    print('镜像：%s' % MIRROR)
    bad = 0
    for name in DOCS:
        ok, msg = check_doc(name, ledger, block)
        print('  %-28s %s' % (name, ('✓ ' + msg) if ok else ('✗ ' + msg)))
        if not ok:
            bad += 1
    sys.exit(0 if bad == 0 else 1)


if __name__ == '__main__':
    main()
