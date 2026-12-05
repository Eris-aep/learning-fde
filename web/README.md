# 阶段 2 · Web 开发

阶段 2（2026-11 起，共 7 周）的内容放在这里：`web/day01/`、`web/day02/`……

## 约定

- 每天一个 `dayXX` 目录，与阶段 1 的 `python/dayXX` 并列；
- 运行方式：在仓库根目录执行 `python web/day01/xxx.py`；
- 阶段 2 的读代码素材放 `web/reading/`，与 `python/reading/` 分开，避免混在一起；
- 阶段 1 的内容不再改动，只作为参考。

## 阶段 1 遗留

阶段 1 的四项能力（读代码、审代码、异常处理、工具化交付）会在阶段 2 里继续用，遇到问题回 `python/` 里翻旧代码即可。

## 阶段 2 · 待办应用： 怎么调这个接口

### 启动

```bash
cd web/day08
python -m uvicorn main:app --reload
```

浏览器打开 <http://127.0.0.1:8000/docs>

![接口文档](day08/docs.png)

### 四个接口

| 方法 | 地址 | 作用 |
|---|---|---|
| GET | /todos | 查全部待办 |
| POST | /todos | 新增一条（JSON：{"text": "..."}） |
| POST | /todos/{id}/done | 标记完成 |
| DELETE | /todos/{id} | 删除一条 |

### 6 条冒烟测试（每次改完代码照着跑一遍）

| # | 步骤 | 期望 | 实际 |
|---|---|---|---|
| 1 | 打开 /docs | 四个接口都列出 | 四个接口都列出 |
| 2 | GET /todos | 200，返回待办列表 | 200，返回待办列表 |
| 3 | POST /todos 提交 {"text":"冒烟测试"} | 200，返回 {"ok":true} | 200，返回 {"ok":true} |
| 4 | POST /todos 提交 {"text":"   "} | 400，detail 提示不能为空 | 400，detail 提示不能为空 |
| 5 | DELETE /todos/999999 | 404，detail 提示不存在 | 404，detail 提示不存在 |
| 6 | POST /todos/ {todo_id} /done | 404，detail 提示待办不存在 | 404，detail 提示待办不存在|

> 分支练习：这行是在 feature-readme 分支上加的。
错误：这行是故意写坏的
