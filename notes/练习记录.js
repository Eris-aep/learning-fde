/* 由 进度自动采集.py 从 练习记录.json 生成，勿手改 */
const PRACTICE = {
 "读代码定位 bug": {
  "s": "done",
  "ev": "第7次读代码（12-16）：day23_read.py 164行13函数，独立定位满减边界 bug 于 apply_discount 第80/82行（> 应改 >=，否则金额恰为200/100不触发满减），day23_fixed.py 已改并新增 total_qty 统计件数、打印总件数；证据 web/reading/day23_read.py + day23_fixed.py + day23_notes.md，提交 ba0e5cc，TASKS.md 第二节第7次标✅完成12-16",
  "date": "2026-12-16 22:01",
  "fd": "2026-12-16"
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
 }
};
