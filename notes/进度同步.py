# -*- coding: utf-8 -*-
"""
把 进度台账.json 转成 进度台账.js（脑图用 <script src> 加载）。
每次改完 进度台账.json 后运行一次：python notes/进度同步.py
"""
import io, os, json

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    src = os.path.join(HERE, '进度台账.json')
    dst = os.path.join(HERE, '进度台账.js')
    data = json.load(io.open(src, encoding='utf-8'))
    js = '/* 由 进度同步.py 从 进度台账.json 生成，勿手改 */\n'
    js += 'const PROGRESS = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n'
    io.open(dst, 'w', encoding='utf-8').write(js)
    print('生成 进度台账.js | 版本', data.get('版本'), '| 最后更新', data.get('最后更新'))

if __name__ == '__main__':
    main()
