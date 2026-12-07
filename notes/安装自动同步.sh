#!/bin/sh
# 一次性安装：让本仓库的 git 提交自动触发进度同步。
# 用法：在 E:/网页/学习FDE 下执行  sh notes/安装自动同步.sh
# 安装后，任何对话（任何终端）在本仓库 commit，都会立即刷新总览与脑图数据。

cd "$(dirname "$0")/.." || exit 1
git config core.hooksPath notes/hooks
chmod +x notes/hooks/post-commit 2>/dev/null
echo "已安装：core.hooksPath = $(git config --get core.hooksPath)"
echo "此后每次 git commit 后会自动运行 notes/进度自动采集.py"
echo "验证：随便做一次提交，然后看 notes/进度台账.json 的版本号是否递增"
