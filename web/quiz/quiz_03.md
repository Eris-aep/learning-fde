# 小测 03 记录

- **日期**：2026-12-19
- **范围**：第 9–11 周（页面调接口、接口文档/冒烟/Git、本机部署演练）+ 回测第 5–8 周 30% + 更早核心 20%
- **形式**：盲写 20 分钟 + 找 bug 10 分钟 + 口述 5 分钟（实际：16:30 开始，盲写做到 17:10 用 40 分钟；找 bug 未作答；口述 4 分钟）

## 三项结果

| 项目 | 结果 | 具体情况 |
|---|---|---|
| 盲写 | ✅ 过 | `quiz_03_blind.py`（33 行）实跑 6 项：空库 GET → `[]`；空标题 POST → 400；合法 POST → `{"ok":true}`；GET 键名恰为 `id`/`title`/`content` 各一条；重启服务后数据仍在；无 traceback。用时 40 分钟 |
| 找 bug | ❌ 未过 | 未作答（`quiz_03_answers.md` 0 字节）。`quiz_03_bug.js` 两处错：① 第 2 行键名 `name`/`text` 应改成 `title`/`content`；② 第 7 行 `body: data` 应改成 `body: JSON.stringify(data)`。`headers: { "Content-Type": "application/json" }` 本来就是对的 |
| 口述 | ❌ 未过 | 4 题：2 对 + 1 半对 + 1 错（未达 3 题）。Q1 ✅（认 TCP/LISTENING 那行）；Q2 ✅（0.0.0.0 对外，127.0.0.1 仅本机）；Q3 半对（git add 暂存区、commit 快照都对；没答出「只 commit 不 add → `no changes added to commit`，不生成提交」）；Q4 ❌（`print(f())` 先输出 `hi` 再输出 `None`；他答"返回打印内容"） |

## 未过点（补测重点）

1. **fetch 调接口（找 bug 题未答）**：① 请求体的键名必须和后端 Pydantic 字段一一对应（`title`/`content`），写成 `name`/`text` 后端缺字段 → 422；② `body` 必须是字符串，要 `JSON.stringify(data)`，直接给对象会被转成 `[object Object]` → 422；③ `headers` 那行本来就是对的，不是每次出错都要对调 headers/body。
2. **`print` 不是 `return`**：函数没写 `return` 时隐式返回 `None`；`print(f())` 先输出 `hi`（f 里 print 的结果），再输出 `None`（返回值的打印）。
3. **`git add` 与 `git commit`**：只 `commit` 不 `add`，git 打印 `no changes added to commit`，不产生新提交（12-14 已真实遇到，不是"没试过"）。

## 补测

- **截止**：2026-12-22 17:30 前（72 小时内）
- **内容**：找 bug 同类新题（页面 fetch 调接口）+ 口述 2 问（`print` 与 `return`、`git add` 与 `git commit`）
- **结果**：✅ **通过（2026-12-19 17:55，补考过）**，自述用时约 30 分钟
  - 找 bug（`quiz_03_retry.js`，答案写在 `quiz_03_answers.md`）：两处全对——第 18 行 `method: "GET"` → `"POST"`（接口只收 POST，GET 不能带 body）；第 19 行 `headers` 的 `Content-Type: text/plain` → `application/json`（声明 body 是 JSON）；改后完整函数正确
  - 口述 Q1：输出两行，先 `A` 再 `None`；`x` 是 `None`，因为 `show` 没有 `return` ✅
  - 口述 Q2：`no changes added to commit`，不生成新提交；要重新 `git add` 再 `commit` ✅
- **转正条件**：补测只记「补考过」；须隔 ≥3 天（12-22 之后）换同类新题再测通过才转「过」

## 备注

- 盲写 6 项全过，是三次小测中第一次盲写当场过。按判定「盲写必过 + 另两项至少过一项」：另两项均未过 → 本场小测未通过。
- 提前闸门：三条事实条件已满足，但小测 3 整体未过 → **大验收不提前**，维持 12-27；12-20 先补测。
- 限时说明：题面写盲写 20 分钟，按他实测基线（55 行 CRUD 约 46–60 分钟）这题应给 35–40 分钟；本次 40 分钟与基线相符，不按超时判负。以后同类题给 35 分钟。
