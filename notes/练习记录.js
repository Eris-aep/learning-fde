/* 由 进度自动采集.py 从 练习记录.json 生成，勿手改 */
const PRACTICE = {
 "读代码定位 bug": {
  "s": "done",
  "ev": "读代码第9次重验(12-30)：day25_read.md 已补齐 Markdown 四问+bug三栏+修复代码+实跑输出；day25_fixed.py 第99行改 PRICE_OUT_PER_M，实跑估算总费用 0.002174 元；bug 行号/原因/改法全对。两处笔误待改：Q1 print_lsit→print_list；Q2 写清函数顺序、去掉'3个'。素材夹 json.loads/isinstance/enumerate/round/三元表达式 5 个未教写法，已认定超纲并写入规格",
  "date": "2026-12-30 22:21",
  "fd": "2026-12-30"
 },
 "FastAPI 应用与路由": {
  "s": "done",
  "ev": "小测3 盲写当场过（6/6，40 分钟）：quiz_03_blind.py 实跑 GET/POST /notes、空标题 400、合法 POST 返回 {\"ok\":true}、GET 键名恰为 id/title/content、重启服务数据仍在、无 traceback。证据 web/quiz/quiz_03.md + quiz_03_blind.py（12-19，工作区）",
  "date": "2026-12-19 22:02",
  "fd": "2026-12-19"
 },
 "headers 与 body 分工": {
  "s": "done",
  "ev": "小测3 12-22 转正复测通过（quiz_03_retest.js，13:18–13:32，14分钟）：行号 13/14、原因全对——headers 的 Content-Type 应为 application/json（原写纯文本），body 须 JSON.stringify(data)（不能直接传对象）；改后完整 addScore 正确。证据 web/quiz/quiz_03_retest_answer.md + quiz_03_retest.js + TASKS.md 第五节第3行",
  "date": "2026-12-23 01:57",
  "fd": "2026-12-23"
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
  "ev": "盲写热手 blind_06（12-21，43 分钟闭卷）：水电费账单 CLI，pay/list/total 3 命令四条验收全过（空表 total=0、list 2 行逐条打印、total=200、无参用法提示不崩）；list 循环 print 已固化（blind_05 失分点不再犯）；第 48 行仍单反斜杠 \\p 触发 SyntaxWarning（写法问题已讲）",
  "date": "2026-12-21 14:00",
  "fd": "2026-12-21"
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
  "s": "done",
  "ev": "小测3 12-22 转正复测口述 2/2 全对：函数无 return 时隐式返回 None，print(f()) 先输出 f 内 print 结果再输出 None；辅助佐证 web/quiz/.py（x = zhunbei() 无 return 打印 None）。证据 TASKS.md 第五节第3行（12-22 转正复测通过）",
  "date": "2026-12-23 01:57",
  "fd": "2026-12-23"
 },
 "Git 提交与推送": {
  "s": "done",
  "ev": "小测3 12-22 转正复测口述 2/2 全对：只 commit 不 add 会提示 no changes added to commit 且不生成提交，须重新 git add 再 commit。证据 TASKS.md 第五节第3行（12-22 转正复测通过）",
  "date": "2026-12-23 01:57",
  "fd": "2026-12-23"
 },
 "部署上线": {
  "s": "done",
  "ev": "阶段2第11周本机部署演练完成12-09（后台启动、0.0.0.0监听、app.log实时写入、杀进程后按清单重启恢复 4 条标准实测通过）；大验收关卡4 交付物核对 12-25 实跑复核通过（day08 4接口+SQLite重启持久化+页面fetch+app.log）。依据 web/TASKS.md 一/六/大验收行 + 学习计划第17节（凭本机启动/日志/重启恢复实跑记录认定已跑通）+ 台账关键事件 12-25 01:40 + commit 14e06a1",
  "date": "2026-12-25 22:09",
  "fd": "2026-12-25"
 },
 "排障记录": {
  "s": "done",
  "ev": "web/README.md「排障记录」3 条真实排障齐全：故障1 端口被占用（winerror 10048 原文+netstat 查 PID+Stop-Process/换端口）、故障2 目录不对（Could not import module \"main\"，Start-Process 的 -WorkingDirectory）、故障3 只监听 127.0.0.1 手机打不开（改 --host 0.0.0.0）；TASKS.md 阶段过关第四条 ✅ 完成 12-09，大验收关卡4 12-25 实跑复核通过。依据 web/TASKS.md + web/README.md + commit 14e06a1",
  "date": "2026-12-25 22:09",
  "fd": "2026-12-25"
 },
 "交付文档 README": {
  "s": "done",
  "ev": "web/README.md 交付文档齐全：启动步骤（uvicorn day08）、四个接口表、6 条冒烟测试（期望/实际两列）、8 步「从零到上线」本机部署清单、3 条排障记录；TASKS.md 阶段过关第四条 ✅ 完成 12-09，大验收关卡4 12-25 实跑复核通过（四接口+SQLite重启持久化+页面fetch+app.log+README清单与排障）。依据 web/TASKS.md + web/README.md + commit 14e06a1",
  "date": "2026-12-25 22:09",
  "fd": "2026-12-25"
 },
 "大模型 API 调用": {
  "s": "done",
  "ev": "阶段3第12周课1-5实跑通过：ai/week12/check_key.py（读到Key长35）、first_call.py（状态码200，content 1+1等于2。）、read_reply.py（stop，输入40 输出46 总86）、multi_turn.py（3轮，第2轮答「你叫小明」）、retry_call.py（正常输出回答1+1等于2。；错Key分支输出Key不对或没带且未崩 exit=0）；依据 notes/排期台账.json w12_lesson1-5 状态已完成+实跑证据、提交 c85b815（课1-4）与 bc66495（课5）；week12 课6日志与交付验收01-03仍待做",
  "date": "2027-01-01 22:00",
  "fd": "2027-01-01"
 }
};
