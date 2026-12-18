/* 由 进度自动采集.py 从 练习记录.json 生成，勿手改 */
const PRACTICE = {
 "读代码定位 bug": {
  "s": "done",
  "ev": "读代码第8次（12-17 提前完成，自述 2 小时 10 分）：day24_read.py 168 行 13 函数；独立定位 count_days 第 68 行用 len(records) 把记录条数(12)当成不同日期数(10)，改字典收集日期后打卡天数 10、日均 31.2；新增 book 命令（三体 5 条合计 151 页、不存在的书不崩，加功能查过 DeepSeek 提示）；笔记 13 行表格 + 3 个代码块；证据 web/reading/day24_fixed.py + day24_notes.md",
  "date": "2026-12-17 22:55",
  "fd": "2026-12-17"
 },
 "FastAPI 应用与路由": {
  "s": "done",
  "ev": "巩固日第3次 A1 盲写 /books 接口：web/quiz/consolidate3_a1.py 用 TestClient 实跑返回 200 与正确 JSON，提交 fc52ba3",
  "date": "2026-12-12",
  "fd": "2026-12-12"
 },
 "headers 与 body 分工": {
  "s": "partial",
  "ev": "巩固日第3次 A2：原先把 headers 与 body 写反，经指正后改正（headers=Content-Type，body=JSON.stringify）；属提示后改对，未独立一次写对；证据 web/quiz/consolidate3_notes.md，提交 fc52ba3",
  "date": "2026-12-12",
  "fd": ""
 },
 "变量 / 类型 / 类型转换": {
  "s": "done",
  "ev": "巩固日第3次 B1：类型判断 5/5 全对（\"12\"=str、12=int、12.0=float、\"12\"+\"12\"=\"1212\"、float 运算=4.0）；证据 web/quiz/consolidate3_notes.md，提交 fc52ba3",
  "date": "2026-12-12",
  "fd": "2026-12-12"
 },
 "参数化查询 ?": {
  "s": "done",
  "ev": "修正前一条保守判定：依据 TASKS.md 第三节巩固日第3次「参数名 vs 列名判断对」+ consolidate3_notes.md C1 正确改法（WHERE category = ? 参数为 fenlei 而非列名），判定独立做对，维持 done；未实跑仅为题干缺数据所致",
  "date": "2026-12-12",
  "fd": "2026-12-12"
 },
 "需求拆解": {
  "s": "partial",
  "ev": "需求拆解第4次（图书馆占座，12-13）：四问4/4齐全、动作表4接口、栏位清单5项、验收句含冲突用例（同座位10-12与11-13应拒绝）。瑕疵：接口命名 POST /gbook、POST /pbook 语义不清（应为资源化路径如 /books/{id}/return、/books/{id}/approve），故记 partial。证据 web/notes/需求拆解_04.md + web/TASKS.md 第四节第4次标✅（未提交工作区）",
  "date": "2026-12-13 22:01",
  "fd": ""
 },
 "列表 / 字典": {
  "s": "partial",
  "ev": "盲写复测 blind_05（12-18，17:10-17:56 共 46 分钟，闭卷）：add/list/total 逻辑、空表 total=0、无参数提示 3/4 通过；第 1 条不过——list 分支 print(list_buys()) 把列表一次性打成一行 [(1,'牛奶',12),(2,'面包',8)]，未逐行打印；另第 36 行路径字符串 \\p 触发 SyntaxWarning。待修后补练、12-19 换题再测",
  "date": "2026-12-18 17:57",
  "fd": ""
 },
 "模块与命令行工具": {
  "s": "done",
  "ev": "盲写复测 blind_05（12-18，17:10-17:56 共 46 分钟，闭卷不看笔记/AI）：待买清单 SQLite 3 命令 add/list/total，四条验收实跑全过（list 2 行、total=20、无参打印用法不崩、空表 total=0），无 traceback；遗留第 36 行路径字符串 \\p 的 SyntaxWarning（新知识点：字符串转义与原始字符串，已讲）；证据 web/quiz/blind_05.py",
  "date": "2026-12-18 18:02",
  "fd": "2026-12-18"
 }
};
