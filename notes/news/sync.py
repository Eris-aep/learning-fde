# -*- coding: utf-8 -*-
"""
把 news/INDEX.md + archive/*.md 解析成 news/data.js
每天自动任务追加新闻后，运行一次本脚本，网页即可看到新条目。
用法：python notes/news/sync.py
"""
import io, os, re, json, glob

HERE = os.path.dirname(os.path.abspath(__file__))

def clean(s):
    return s.strip().replace('\n', ' ').strip()

def load():
    idx = io.open(os.path.join(HERE, 'INDEX.md'), encoding='utf-8').read()
    # 索引：日期 | 分类 | 标题 | 来源 | 价值
    meta = {}
    order = []
    for line in idx.splitlines():
        if not re.match(r'^\|\s*20\d\d-', line):
            continue
        cells = [clean(c) for c in line.strip().strip('|').split('|')]
        if len(cells) < 5:
            continue
        date, cat, title, source, value = cells[:5]
        meta[title] = {'date': date, 'cat': cat, 'source': source, 'value': value}
        order.append(title)

    # 详情：从所有 archive 里按序号提取（INDEX 与 archive 序号一一对应）
    detail = []
    for path in sorted(glob.glob(os.path.join(HERE, 'archive', '*.md'))):
        doc = io.open(path, encoding='utf-8').read()
        for block in re.split(r'\n(?=#### )', doc):
            if not block.startswith('#### '):
                continue
            m = re.search(r'^####\s+\d+\.\s*(.+)$', block, re.M)
            if not m:
                continue
            link = re.search(r'\*\*链接：\*\*\s*(\S+)', block)
            summ = re.search(r'\*\*摘要：\*\*\s*(.+)', block)
            rel = re.search(r'\*\*跟你的关系：\*\*\s*(.+)', block)
            detail.append({
                'url': link.group(1).strip() if link else '',
                'sum': clean(summ.group(1)) if summ else '',
                'rel': clean(rel.group(1)) if rel else '',
            })

    items = []
    for i, title in enumerate(order):
        m = meta[title]
        d = detail[i] if i < len(detail) else {}
        items.append({
            'date': m['date'], 'cat': m['cat'], 'title': title,
            'source': m['source'], 'value': m['value'],
            'url': d.get('url', ''), 'sum': d.get('sum', ''), 'rel': d.get('rel', ''),
        })

    # 代码级去重保护：同一 URL 或同一标题只保留第一条。
    # 采集任务的内容里已要求按链接去重，这里是最后一道闸，防止重复条目进入页面。
    seen_url, seen_title, deduped = set(), set(), []
    for it in items:
        u = (it.get('url') or '').strip()
        t = (it.get('title') or '').strip()
        if (u and u in seen_url) or (t and t in seen_title):
            continue
        if u:
            seen_url.add(u)
        if t:
            seen_title.add(t)
        deduped.append(it)
    if len(deduped) != len(items):
        print('去重：原始 %d 条，去掉重复 %d 条，保留 %d 条' % (len(items), len(items) - len(deduped), len(deduped)))
    items = deduped
    return items

def main():
    items = load()
    js = '/* 由 sync.py 从 INDEX.md + archive/*.md 自动生成，勿手改 */\n'
    js += 'const NEWS=' + json.dumps(items, ensure_ascii=False, indent=1) + ';\n'
    out = os.path.join(HERE, 'data.js')
    io.open(out, 'w', encoding='utf-8').write(js)
    print('生成 data.js，条目数：', len(items))

if __name__ == '__main__':
    main()
