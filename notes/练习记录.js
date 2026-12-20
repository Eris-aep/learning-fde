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
  "ev": "小测3 盲写当场过（6/6，40 分钟）：quiz_03_blind.py 实跑 GET/POST /notes、空标题 400、合法 POST 返回 {\"ok\":true}、GET 键名恰为 id/title/content、重启服务数据仍在、无 traceback。证据 web/quiz/quiz_03.md + quiz_03_blind.py（12-19，工作区）",
  "date": "2026-12-19 22:02",
  "fd": "2026-12-19"
 },
 "headers 与 body 分工": {
  "s": "partial",
  "ev": "小测3 找 bug 初测未过：quiz_03_bug.js 第 7 行 body:data 应为 JSON.stringify(data)；补测识别 headers Content-Type text/plain→application/json 并写出正确完整函数。仅记补考过，待 12-22 复测转正。证据 web/quiz/quiz_03.md（12-19）",
  "date": "2026-12-19 22:02",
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
  "ev": "巩固日第5次 需求拆解（宿舍报修，12-20 改完验收）：四问齐全（学生上报/宿管查询与更新）、动作表3接口、栏位4项（宿舍/设备/状态）、验收句含维修后状态改为已修；但接口命名为 POST /shangbao、GET /chaxun、POST /gengxin（拼音+动词、非资源化路径，且更新接口未带资源 id），未达可交付标准，记 partial。证据 web/notes/需求拆解_05.md + web/TASKS.md 三/巩固日第5次（12-20 工作区未提交）",
  "date": "2026-12-20 22:01",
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
 },
 "请求体与 Pydantic 校验": {
  "s": "done",
  "ev": "小测3 盲写当场过（6/6，40 分钟）：quiz_03_blind.py 用 Pydantic 模型接收 title/content，空标题由 HTTPException 400 拦截，合法请求体写入成功。证据 web/quiz/quiz_03.md + quiz_03_blind.py（12-19，工作区）",
  "date": "2026-12-19 22:02",
  "fd": "2026-12-19"
 },
 "HTTPException 与状态码": {
  "s": "done",
  "ev": "小测3 盲写当场过（6/6，40 分钟）：quiz_03_blind.py 对 title 为空 raise HTTPException(status_code=400)，实跑空标题 POST 返回 400。证据 web/quiz/quiz_03.md + quiz_03_blind.py（12-19，工作区）",
  "date": "2026-12-19 22:02",
  "fd": "2026-12-19"
 },
 "fetch 发 GET / POST": {
  "s": "partial",
  "ev": "小测3 找 bug 初测未作答（未过）；补测 2/2：quiz_03_retry.js 第 18 行 method GET→POST、改后完整 addScore 正确。仅记补考过，须 12-22 后换新题复测才转「过」，故记 partial 待巩固。证据 web/quiz/quiz_03.md + quiz_03_retry.js + quiz_03_answers.md（12-19）",
  "date": "2026-12-19 22:02",
  "fd": ""
 },
 "接口字段命名与返回结构": {
  "s": "partial",
  "ev": "小测3 找 bug 初测未作答：quiz_03_bug.js 第 2 行请求体键名 name/text 与后端 Pydantic 字段 title/content 不对应导致 422；补测新题未覆盖字段命名，维持 partial 待巩固。证据 web/quiz/quiz_03.md（12-19）",
  "date": "2026-12-19 22:02",
  "fd": ""
 },
 "函数 / return / 参数": {
  "s": "partial",
  "ev": "小测3 口述初测未过：Q4 print(f()) 答「返回打印内容」（实为先输出 hi 再输出 None，因函数无 return）；补测 Q1 正确答出先 A 后 None、x 是 None。仅记补考过，待 12-22 复测转正。证据 web/quiz/quiz_03.md（12-19）",
  "date": "2026-12-19 22:02",
  "fd": ""
 },
 "Git 提交与推送": {
  "s": "partial",
  "ev": "小测3 口述初测未过：Q3 只答出 add 暂存/commit 快照，未答出只 commit 不 add 会提示 no changes added to commit 且不生成提交；补测 Q2 正确答出该提示与需重新 git add 再 commit。仅记补考过，待 12-22 复测转正。证据 web/quiz/quiz_03.md（12-19）",
  "date": "2026-12-19 22:02",
  "fd": ""
 }
};
