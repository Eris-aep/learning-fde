/* 书库数据源（书籍 / 知识点 / 五层）——外置文件，供 书籍知识库.html 与 进度自动采集.py 共用。
   新增书籍改 BOOKS，新增知识点改 POINTS；页面计数与筛选自动重算。 */
/* ============ 数据源 1：书籍 ============ */
const BOOKS=[
/* A 类：FDE 专著 */
{id:'fan',tier:1,t:'前线部署工程师(FDE)：人工智能时代的客户价值交付',en:'无英文原名（中文原创）',a:'范冰（@XDash）',pub:'人民邮电出版社 · 2026-10 · 240页',isbn:'ISBN 9787115707178',url:'https://e.dangdang.com/products/1901404408.html',why:'按项目全流程展开：问题甄别→客户获取→激活部署→续约维护→增收→规模化复制；附 180 天本土团队实战。'},
{id:'bing',tier:1,t:'FDE前线部署工程师：企业AI转型与智能体工程化交付',en:'无英文原名（中文原创）',a:'邴越（阿里云 MVP，前淘宝/美团）',pub:'清华大学出版社 · 2026-10',isbn:'ISBN 9787302729556',url:'https://baike.baidu.com/item/%E5%89%8D%E6%B2%BF%E9%83%A8%E7%BD%B2%E5%B7%A5%E7%A8%8B%E5%B8%88/69623981',why:'以「价值优先」为主线，讲 DIVE 求解法、RAG 与智能体工程、PoC 验证验收、数据合规治理；含企业知识库与电商舆情两个实战案例。'},
{id:'fan2',tier:1,t:'FDE：AI落地实战指南',en:'无英文原名（中文原创）',a:'樊中恺',pub:'人民邮电出版社（图灵原创）· 2026 · 约9万字',isbn:'套装 ISBN 9787115707499',url:'https://mp.weixin.qq.com/s?__biz=MjM5Njc0MjIwMA==&mid=2649844760&idx=1&sn=92301ec9df9b14ff0931312ca1ac9b6b',why:'七篇结构：认知/能力/方法/技术/交付/案例/成长；附能力自测表、访谈模板、Demo 设计模板、检查清单、60 题面试题库、75 词术语表。'},
{id:'wang',tier:1,t:'FDE造局：AI落地一线实战指南',en:'无英文原名（中文原创）',a:'王可新（前腾讯总监）',pub:'电子工业出版社 · 2026-11 · 216页',isbn:'ISBN 9787121536526',url:'https://www.tenlong.com.tw/products/9787121536526',why:'核心主张「先造局，再交付」：识局/算局/布局/护局四篇，配 50 余个现场清单、访谈十问法、一页纸 ROI 框架、分层话术模板。'},
{id:'huang',tier:1,t:'企业本体论：人人都是FDE',en:'无英文原名（中文原创）',a:'黄佳（笔名咖哥）',pub:'人民邮电出版社 · 2026-10 · 249页',isbn:'ISBN 9787115708816',url:'https://www.ptpress.com.cn/publishing/book/ac5c25682c313f87c70645b40b44a5b8',why:'用一笔 347 元退款走完云帆项目 10 站：IART 框架、五层本体架构、六维权限矩阵、80 多幅图；有配套开源项目。'},
/* B 类：Palantir 五书 */
{id:'looming',tier:2,t:'末日巨塔',en:'The Looming Tower: Al-Qaeda and the Road to 9/11',a:'Lawrence Wright（劳伦斯·赖特）',pub:'Knopf · 2006 · 2007 年普利策非虚构奖',isbn:'—',url:'https://blog.zhangky.com/posts/2026/10/2026-10-09-pltr-fde-01-looming-tower-origin',why:'Palantir 入职书单之一。核心一课：组织说「数据不通」时，八成不通的不是数据，是人。'},
{id:'interview',tier:2,t:'洞察人心（用户访谈）',en:'Interviewing Users',a:'Steve Portigal',pub:'—',isbn:'—',url:'https://blog.zhangky.com/posts/2026/10/2026-10-16-pltr-fde-02-interviewing-users-craft',why:'Palantir 入职书单之一。训练的是「在客户现场问到真正的问题」——拼图的前提是知道每块碎片长什么样。'},
{id:'impro',tier:2,t:'即兴',en:'Impro',a:'Viola Spolin',pub:'1979（原版）',isbn:'—',url:'https://blog.zhangky.com/posts/2026/10/2026-10-23-pltr-fde-03-impro-gtd-mindset',why:'Palantir 入职书单之一。训练看穿政治阻力——技术异议常常不是技术意见。'},
{id:'gtd',tier:2,t:'搞定',en:'Getting Things Done',a:'David Allen',pub:'—',isbn:'—',url:'https://blog.zhangky.com/posts/2026/10/2026-10-23-pltr-fde-03-impro-gtd-mindset',why:'Palantir 入职书单之一。训练在无边界工作中不被活淹死。'},
{id:'principles',tier:2,t:'原则',en:'Principles',a:'Ray Dalio（瑞·达利欧）',pub:'—',isbn:'—',url:'https://blog.zhangky.com/posts/2026/10/2026-10-30-pltr-fde-04-principles-ai-hype',why:'Palantir 入职书单近年版本（早期回忆只列四本，不含这本）。'},
/* C 类：五层能力书单 */
{id:'momtest',tier:3,t:'妈妈测试（中译名参考）',en:'The Mom Test',a:'Rob Fitzpatrick',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'专治「带着方案去问，对方出于礼貌一直点头」。建议只吃透前几章讲「怎么问不出假话」的部分。',layer:'现场发现'},
{id:'crucial',tier:3,t:'关键对话',en:'Crucial Conversations',a:'Kerry Patterson 等',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'高压与利益冲突中先搭安全感。留给冲突现场读，遇上了会想起里面的路数。',layer:'现场发现'},
{id:'pyramid',tier:3,t:'金字塔原理',en:'The Pyramid Principle',a:'Barbara Minto（芭芭拉·明托）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'结论先行、以上统下、MECE。只需读这几章，剩下靠写。',layer:'价值诊断'},
{id:'leanana',tier:3,t:'精益分析',en:'Lean Analytics',a:'Alistair Croll',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'按阶段分指标。只读自己当前所在那段，别通读。',layer:'价值诊断'},
{id:'pricing',tier:3,t:'定价制胜',en:'定价制胜',a:'Hermann Simon（赫尔曼·西蒙）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'重点看价值定价部分。防止 FDE 按人天算钱，把自己做成外包。',layer:'价值诊断'},
{id:'systems',tier:3,t:'系统之美（Thinking in Systems 中译）',en:'Thinking in Systems',a:'Donella Meadows（德内拉·梅多斯）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'存量、流量、反馈回路。只读前半本，后半偏理论；读完试着画客户流程的因果回路图。',layer:'系统与流程'},
{id:'goal',tier:3,t:'目标',en:'The Goal',a:'Eliyahu M. Goldratt（高德拉特）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'用小说讲透约束理论：找出那个约束，其他地方优化全是浪费。一个周末能看完。',layer:'系统与流程'},
{id:'reeng',tier:3,t:'企业再造',en:'Reengineering the Corporation',a:'Michael Hammer（迈克尔·哈默）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'信息技术该复制旧流程还是重新设计？落在一句话：先问该不该做，再问怎么做。',layer:'系统与流程'},
{id:'ddd',tier:3,t:'领域驱动设计',en:'Domain-Driven Design',a:'Eric Evans（埃里克·埃文斯）',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'真正要用的就「统一语言」和「限界上下文」两章，读到能画出项目边界图就停。',layer:'领域建模与工程'},
{id:'ddia',tier:3,t:'数据密集型应用系统设计',en:'Designing Data-Intensive Applications',a:'Martin Kleppmann',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'复制、事务、分区。当字典用，遇到问题再翻对应章节，从头读会忘光。',layer:'领域建模与工程'},
{id:'evol',tier:3,t:'演进式架构',en:'Building Evolutionary Architectures',a:'Neal Ford 等',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'看「适应度函数」那部分：让架构跟着业务变，而不是每次推倒重来。',layer:'领域建模与工程'},
{id:'aieng',tier:3,t:'AI 工程',en:'AI Engineering',a:'Chip Huyen',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'从工程视角（不是科研视角）讲 AI 应用：评估、RAG、微调、Agent、上线运营。当主线读。',layer:'AI 原生交付'},
{id:'dmls',tier:3,t:'设计机器学习系统',en:'Designing Machine Learning Systems',a:'Chip Huyen',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'数据分布、反馈回路、生产监控——判断「系统上线后会怎么坏」的底子。',layer:'AI 原生交付'},
{id:'genpat',tier:3,t:'生成式 AI 设计模式',en:'Generative AI Design Patterns',a:'Lakshmanan & Hapke',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'当工具书翻：RAG、多 Agent、工具调用、护栏这些模式，用的时候直接抄。',layer:'AI 原生交付'},
{id:'llmhand',tier:3,t:'LLM 工程师手册',en:"The LLM Engineer's Handbook",a:'Iusztin & Labonne',pub:'—',isbn:'—',url:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html',why:'LLMOps 流水线光看概念学不会，代码多，跟着做一遍比只读有用。',layer:'AI 原生交付'},
/* D 类：2026-12 增量采集（FDE 三部曲入门篇 + 甲方视角转型书） */
{id:'shouji',tier:1,t:'FDE实战手记：AI落地第一课',en:'无英文原名（中文原创）',a:'高承实（FDE 三部曲作者、企业AI落地实践者）',pub:'人民邮电出版社 · 2026-10 · 7.3万字（电子书/网络出版，未标页数）',isbn:'原文未给出',url:'https://e.dangdang.com/touch/products/1901403698.html',why:'三部曲里的入门篇，用故事和常识把深水区方法论翻成浅水区读物：15 章走完进场→试点→推广→移交，番外附十行业落地笔记，每章带「工具箱」，对零基础最友好。'},
{id:'renji',tier:3,t:'人机共舞：智能型组织的AI进化',en:'无英文原名（中文原创）',a:'李思涵（浙大管理学博士）、吴晓波（浙大管院教授）、姚滨晖（吉利控股集团CDO）',pub:'机械工业出版社 · 2026-10 · 244页',isbn:'ISBN 9787111820659',url:'https://ebooks.cmpbook.com/detail?id=30531',why:'甲方视角的转型落地书：组织最小单元从「岗位+流程」变为「人+智能体+数据流」，给出战略/组织/研发/运营/用户五层协同与四大支点，用吉利 AI 转型做样本，补的正是「系统交付进去之后怎么留下来」这一环。'}
];

/* ============ 数据源 2：知识点 ============ */
/* layer: 0岗位认知 1现场发现 2价值诊断 3系统与流程 4领域建模与工程 5AI原生交付 */
/* ver: exact精确 / topic主题 / relay转述 */
const POINTS=[
/* 岗位认知 */
{t:'FDE 是「拼图的人」，不是「外派工程师」',c:'客户说「我们数据不通」，八成不通的不是数据，是人——是部门墙、保密级别、没人有权跨过去。外派工程师的目标是把需求做完；FDE 的目标是先搞清楚需求到底是什么。判断标准：他是在接管道，还是在把碎片拼到一张桌子上。',b:'looming',loc:'书评引 9·11 调查委员会报告第 8 章「The System Was Blinking Red」',layer:0,kind:'认知',ver:'relay',src:'https://blog.zhangky.com/posts/2026/10/2026-10-09-pltr-fde-01-looming-tower-origin'},
{t:'Dev 与 Delta：一个能力服务多客户 vs 一个客户解决多问题',c:'Palantir 内部把工程师分两类。Dev 造的是「一个能力，卖给很多客户」；Delta（就是 FDE）造的是「一个客户，很多能力」，直接嵌在客户现场。分不清这个，就容易把 FDE 当成普通开发或普通售前。',b:'looming',loc:'Palantir 官方博客「Dev versus Delta」；书评亦有整理',layer:0,kind:'认知',ver:'topic',src:'https://getreqflow.com/fde/reading'},
{t:'责任边界：从第一次客户对话到生产交付，端到端负责',c:'Palantir 招聘原文写得很硬：responsible from first customer conversation through production delivery。售前签完单就走，FDE 签完单才刚开始。判断一份工作是不是真 FDE，先看它要不要对上线结果负责。',b:'looming',loc:'Palantir 在 Built In 等平台发布的 FDE 岗位描述',layer:0,kind:'认知',ver:'exact',src:'https://blog.zhangky.com/posts/2026/10/2026-10-09-pltr-fde-01-looming-tower-origin'},
{t:'交付物是一个可运行、可验证、可迁移的系统',c:'FDE 的公式：本体论的 WHAT（业务本质）+ 工程的 HOW（技术实现）+ 规范要求（合规保障），三者在现场融合。只交一个能演示的 Demo 不算交付。',b:'huang',loc:'书中「FDE现场交付公式」（书评摘录配图）',layer:0,kind:'认知',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MzA3NTIzMzIxNQ==&mid=2652949820&idx=1&sn=33fda17332e639704603f845db3f03ba'},
{t:'问对问题比写代码更难：先把客户的问题定义对',c:'Palantir 给新员工发的五本书没有一本是教软件操作的：一本讲情报失灵、一本讲用户访谈、一本讲时间管理、一本 1979 年即兴表演手册、一本《原则》。逻辑是：软件能在工位学，读懂一个房间、在错误描述里找到真问题，只能在书里先打预防针。',b:'interview',loc:'Palantir 入职五书清单（forwarddeployedbook.com 专题 + 前员工回忆，综合整理）',layer:0,kind:'认知',ver:'relay',src:'https://blog.zhangky.com/posts/2026/10/2026-10-09-pltr-fde-01-looming-tower-origin'},
/* 现场发现 */
{t:'不要诱导式提问：别问「是不是审批太慢了」',c:'带着方案去问，对方出于礼貌会一直点头。正确问法是「上一次这个流程走完花了多久，中间卡在哪儿」。书单作者的做法：读完拿三个人练手，回来对笔记，数自己有多少句是在诱导。',b:'momtest',loc:'书单推荐语：「前面讲怎么问不出假话的几章」',layer:1,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'听到的话分三类：事实 / 判断 / 诉求',c:'现场记录时不要混着记。事实是「这个流程昨天走了 3 天」，判断是「我觉得太慢了」，诉求是「能不能改成自动」。三类的处理方式完全不同——只有事实能拿来做基线。',b:'momtest',loc:'书单作者在「现场发现」层的经验总结（配图说明）',layer:1,kind:'方法',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'看员工什么时候绕开系统用 Excel，那才是真东西',c:'客户嘴里的「系统不好用」翻译过来可能是十件事。别急着记需求，先坐下来看人怎么干活——绕开系统的那一步，暴露的才是真实流程缺口。',b:'momtest',loc:'书单作者「现场发现」层经验（网易文章配图文案）',layer:1,kind:'经验',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'访谈十问法',c:'把客户访谈结构化成十个固定问题，避免现场漏问或跟着客户的节奏走。这是可复制、可交给新人用的清单型工具。',b:'wang',loc:'《FDE造局》护局/识局篇，书评明确列出「访谈十问法」',layer:1,kind:'工具',ver:'topic',src:'https://item.winxuan.com/1204614642'},
{t:'高压冲突里先搭安全感，再谈方案',c:'客户高层和质量部门当你面吵起来是常事。这种场面下先处理安全感，再处理内容；书里给了一套在高压和利益冲突里把安全感先搭起来的方法。',b:'crucial',loc:'书单推荐语：「留给冲突现场读」',layer:1,kind:'经验',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'真需求藏在「出了事是谁签名」里',c:'保险公司想做「AI 自动审核」，FDE 在理赔部门观察两周后发现：理赔员处理一单 40 分钟，最耗时的是核对材料。但一句「出了事是我的名字挂在上面呢」改变整个项目——最终改成「AI 预读 + 人工决策」，处理时间从 40 分钟降到 23 分钟。',b:'fan2',loc:'书中保险公司理赔审核案例（公众号书评详述）',layer:1,kind:'案例',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MjM5Njc0MjIwMA==&mid=2649844760&idx=1&sn=92301ec9df9b14ff0931312ca1ac9b6b'},
/* 价值诊断 */
{t:'进现场第一件事是问基线：现在多久、多少钱、错多少',c:'没有基线，后面所有 ROI 都是编的。跟老板聊别讲架构，他只关心这三个数里哪个能动、动多少、多久见效。把代码翻译成这三个数，才会拿到资源。',b:'pyramid',loc:'书单「价值诊断」层开篇经验（网易文章）',layer:2,kind:'方法',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'结论先行、以上统下、MECE',c:'现场收来的判断是一堆散点，要让决策者三十秒听懂。书单作者的做法：每次汇报先写一页，再往上加证据。方案完整不等于表达有效。',b:'pyramid',loc:'书单推荐语明确点名这三件事；「每次汇报先写一页」为作者经验',layer:2,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'不同阶段看不同指标，用错指标会把团队带进沟里',c:'这本书按阶段分指标。只读自己当前所在那段，别通读——这点对时间有限的人很关键。',b:'leanana',loc:'书单推荐语：「它按阶段分指标，你只读自己当前所在那段」',layer:2,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'价值定价：别按人天算钱',c:'FDE 最容易掉的坑就是按人天计价——活干成了，却变成了外包，还没法规模化。这本书的价值定价部分能把人拽出来。',b:'pricing',loc:'书单推荐语：「重点看价值定价那部分」',layer:2,kind:'经验',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'机会判断矩阵 + 一页纸 ROI 框架',c:'把有限时间投向高价值场景，用一页纸把 ROI 讲清楚。这是「算局篇」的两个核心工具，配合 50 余个现场清单一起用。',b:'wang',loc:'《FDE造局》算局篇（书评明确列出工具名）',layer:2,kind:'工具',ver:'topic',src:'https://www.tenlong.com.tw/products/9787121536526'},
/* 系统与流程 */
{t:'客户给你的流程，十有八九本身就是坏的',c:'照原样写成代码，只是让错误跑得更快。拿到流程图，第一反应是找那个「所有人都等着它」的节点，先问能不能删；删不掉再谈优化。',b:'systems',loc:'书单「系统与流程」层开篇经验（网易文章）',layer:3,kind:'经验',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'局部最优加起来不等于整体最优',c:'每个部门都把自己那段做到最优，整体反而更慢。这在现场看一次就懂，书上讲得比较玄。',b:'goal',loc:'书单「系统与流程」层经验总结（网易文章）',layer:3,kind:'认知',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'存量、流量、反馈回路：先看清结构再插手',c:'FDE 面对的都是别人的流程，得看清存量、流量、反馈回路，才知道往哪儿插一脚才有用。检验方法：读完试着画一张客户流程的因果回路图，画不出来说明还没看懂。',b:'systems',loc:'书单推荐语：「只读前面讲这几样东西的部分」',layer:3,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'约束理论：找出那个约束，其他地方优化全是浪费',c:'用一本小说的篇幅讲透。当小说读，一个周末看完；记住一句就够——瓶颈决定产出，非瓶颈的优化是假象。',b:'goal',loc:'书单推荐语（网易文章「系统与流程」层）',layer:3,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'先问该不该做，再问怎么做',c:'这本书回答一个要命的问题：信息技术到底该复制旧流程，还是重新设计流程。书名容易误会，重点落在「先问该不该做」。',b:'reeng',loc:'书单推荐语（网易文章「系统与流程」层）',layer:3,kind:'认知',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
/* 领域建模与工程 */
{t:'统一语言 + 限界上下文：跨部门语义冲突不是技术问题',c:'同一个客户在三个系统里有三个 ID，状态中文名一样但含义不同——这种事不解决，写的每个 Agent 都会在关键地方答错。做法是做一张领域词汇表，把客户嘴里那些词的准确含义写下来，让业务方签字，后面争论都回到这张表。',b:'ddd',loc:'书单推荐语明确点名「统一语言和限界上下文」两章；词汇表做法为作者经验',layer:4,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'失败了这个单子怎么算：状态机与补偿',c:'客户问「失败了这个单子怎么算」，答不上来就别谈上线。要把状态流转和补偿动作在建模阶段就写清楚，而不是上线后靠人工兜。',b:'ddd',loc:'书单「领域建模与工程」层作者经验（网易文章）',layer:4,kind:'经验',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'复制 / 事务 / 分区：当字典用，遇到再翻',c:'客户现场的系统一定会遇到这些底层问题，不理解就连定位都做不到。但从头读会忘光，正确用法是遇到实际问题翻对应章节。',b:'ddia',loc:'书单推荐语（网易文章第四层）',layer:4,kind:'工具',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'适应度函数：让架构跟着业务变',c:'FDE 交付的系统要一直跟着业务改。一开始就做死，后面每次变更都像动手术。适应度函数解决的是「怎么让架构跟着业务变，而不是每次推倒重来」。',b:'evol',loc:'书单推荐语：「看适应度函数那部分」',layer:4,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'Agent 上线前的六问：它是谁 / 知道什么 / 能做什么 / 与谁协作 / 如何变化 / 如何被追责',c:'缺了这六道准入考题，Agent 只会成为企业内部混乱的放大器：部门语义不统一、权责边界模糊、权限随意漂移，原本人工流程里的漏洞会被无限放大，项目永远停在演示环境。',b:'huang',loc:'第1章 1.6「本体论」、图1-10「退款助手的六问定位页」、1.5「六问体检清单」',layer:4,kind:'方法',ver:'exact',src:'https://item.winxuan.com/1204588864'},
{t:'「未查到发票」不等于「没有发票」',c:'财务系统返回「未查到发票」，Agent 不能直接判定业务不成立。一笔 347 元退款为何不能自动批准？500 元可以一键退、500.01 元却卡住？这类细节正是 FDE 要解决的业务难点，不是调 Prompt 能解决的。',b:'huang',loc:'第1章章首现场「云帆第1站开工」、1.1「从责任争议出发」',layer:4,kind:'案例',ver:'exact',src:'https://www.ptpress.com.cn/publishing/book/ac5c25682c313f87c70645b40b44a5b8'},
{t:'企业本体五层架构：数据证据 → 语义关系 → 动作流程 → 治理策略 → Agent 操作',c:'L1 数据与证据（缺失后果：Agent 编造、引用过期）、L2 语义与关系（名词混乱）、L3 动作与流程（只会分析不能闭环）、L4 治理与策略（越权失控）、L5 Agent 操作层（漂移、不可复盘）。这张图还给了本书五层架构与 Palantir 三层架构的映射。',b:'huang',loc:'图4-2「企业本体五层架构」、图4-6「与 Palantir 三层架构的映射关系」',layer:4,kind:'框架',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MzA3NTIzMzIxNQ==&mid=2652949820&idx=1&sn=33fda17332e639704603f845db3f03ba'},
{t:'Agent 自主层级 L1–L5：从人主导到全自主',c:'L1 操作者（人主导）、L2 协作者（Copilot 生成代码）、L3 顾问（遇专业判断咨询人）、L4 审批者（仅遇阻时介入，如退款 Agent）、L5 观察者（全自主，人只能监控/急停）。设计时要明确当前场景在哪一层，不要含糊。',b:'huang',loc:'图3-5「Agent自主层级模型」、图3-6「业务场景定位坐标系」',layer:4,kind:'框架',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MzA3NTIzMzIxNQ==&mid=2652949820&idx=1&sn=33fda17332e639704603f845db3f03ba'},
{t:'无本体 Agent vs 有本体 Agent：失败定位的差别最大',c:'无本体 Agent 失败时只能说「Agent 答错了」；有本体 Agent 能精准定位到对象 / 规则 / 证据 / 动作。其余差别：文本匹配 vs 对象关系识别、直连接口 vs Action Contract、聊天记录回溯 vs 全链路日志。',b:'huang',loc:'表1-2「无本体Agent与有本体Agent的核心差异对比」',layer:4,kind:'框架',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MzA3NTIzMzIxNQ==&mid=2652949820&idx=1&sn=33fda17332e639704603f845db3f03ba'},
{t:'错误主体必须在状态改变前被拦截',c:'书里把实操要点提炼成可直接复制的行动原则，例如：先填 IART 框架信息再申请写入权限；将自主层级 L3 到 L4 写成升级条件而不是愿景；专家原话优先进入规则候选区；错误主体必须在状态改变前被拦截。',b:'huang',loc:'书中「现场小节标题」被书评逐条摘录',layer:4,kind:'方法',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MzA3NTIzMzIxNQ==&mid=2652949820&idx=1&sn=33fda17332e639704603f845db3f03ba'},
{t:'云帆项目的三个角色：业务成功 / 领域洞察 / 工程落地',c:'书里没有塑造一个无所不能的「FDE 英雄」，而是组了一个团队：小雪聚焦业务成功，老陈提供领域洞察并打通业务逻辑与技术实现，阿哲负责工程落地。每章三段式：章首现场冲突 → 云帆现场拆解 → 收工给结论。',b:'huang',loc:'书籍介绍与三段式写作结构（出版社 / 书评）',layer:4,kind:'框架',ver:'exact',src:'https://www.ptpress.com.cn/publishing/book/ac5c25682c313f87c70645b40b44a5b8'},
{t:'IART 框架 + 六维权限矩阵 + 五层架构',c:'这本书给出的三套工具：IART 本体框架、五层企业本体架构、六维权限管控矩阵，配合云帆项目 10 站实战。重点是「先建设本体、赋予 Agent 可治理的位置，再谈执行能力」。',b:'huang',loc:'书籍内容提要（国家出版发行信息公共服务平台）',layer:4,kind:'框架',ver:'exact',src:'https://book.cppinfo.cn/Encyclopedias/home/index?id=5142180'},
/* AI 原生交付 */
{t:'先攒 50 条黄金测试集，再谈演示',c:'AI 不稳定：同样的问题两次答案可能不一样。书单作者做完一个 RAG 先攒五十条黄金测试集。上线前记五个数：问对没有、引用对不对、答不上来有没有老实说、花了多少毫秒、花了多少钱。',b:'aieng',loc:'书单「AI原生交付」层开篇经验（网易文章）',layer:5,kind:'方法',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'工具分只读和会动手的；发邮件、改订单留人工确认',c:'查数据的随便调；发邮件、改订单这类会动真实数据的，一定留人工确认。降级路径也要提前想好——模型挂了系统怎么接着跑，别等出事再补。',b:'aieng',loc:'书单「AI原生交付」层作者经验（网易文章）',layer:5,kind:'经验',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'AI Engineering 是工程视角，不是科研视角',c:'从评估、RAG、微调一路讲到 Agent 和上线运营，是少数从工程视角写 AI 应用的书。当主线读，它会给一张完整的图。',b:'aieng',loc:'书单推荐语（网易文章第五层）',layer:5,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'就算用现成大模型，数据分布 / 反馈回路 / 生产监控照样成立',c:'这三样是判断「系统上线后会怎么坏」的底子。不需要自己训模型也会用到。',b:'dmls',loc:'书单推荐语：「挑这几章读」',layer:5,kind:'方法',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'模式库：RAG / 多 Agent / 工具调用 / 护栏',c:'现场拼系统没时间从零设计，需要现成套路库。当工具书翻，用到哪个模式抄哪个。',b:'genpat',loc:'书单推荐语（网易文章第五层）',layer:5,kind:'工具',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'LLMOps 流水线跟着代码跑一遍',c:'光看概念永远学不会，这本书代码多，跟着做一遍比只读有用。',b:'llmhand',loc:'书单推荐语（网易文章第五层）',layer:5,kind:'工具',ver:'topic',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
{t:'官方文档跟着最新版走：MCP 规范、模型价格、安全说明',c:'书来不及写这些变化快的内容。书用来建立地图，官方文档用来校准细节。',b:'aieng',loc:'书单作者提醒（网易文章第五层）',layer:5,kind:'经验',ver:'relay',src:'https://www.163.com/dy/article/LD58K89L0511805E_pdya11y.html'},
/* 专著独有方法论 */
{t:'全流程闭环八步：线索筛选 → 现场尽调 → MVD 小切口 → 用户激活 → 价值举证 → 续约扩容 → 资产沉淀 → 行业复制',c:'这是范冰这本书的骨架，也是判断一个 FDE 项目是否走完的标准。很多团队只做到「上线」，后面四步全缺，所以做一单亏一单。',b:'fan',loc:'当当云阅读书籍介绍「全路闭环流程」',layer:0,kind:'框架',ver:'exact',src:'https://e.dangdang.com/products/1901404408.html'},
{t:'反常识项目纪律：敢拒项目、敢控边界、敢做正确取舍',c:'书里明确把「敢拒项目」写进方法论，并附 180 天本土创业团队完整实战演示、尽调清单、场景判断标准、异常信号框架、价值度量指标。',b:'fan',loc:'当当云阅读书籍介绍「反常识项目纪律」「工具体系可复用」',layer:2,kind:'经验',ver:'exact',src:'https://e.dangdang.com/products/1901404408.html'},
{t:'先造局，再交付：写代码之前先推动各方达成共识',c:'针对「技术越强，越容易失速」的困境，核心解法是先把客户、业务方、IT 部门和管理层拉到同一张桌子上。四篇结构：识局（穿透伪需求、速通陌生行业、画业务地图）、算局、布局（需求翻译术、分层沟通、评估体系）、护局（客户异议、PoC 到上线的死亡陷阱）。',b:'wang',loc:'《FDE造局》书籍介绍（天珑书局 / 文轩网）',layer:1,kind:'框架',ver:'exact',src:'https://www.tenlong.com.tw/products/9787121536526'},
{t:'DIVE 求解方法：从业务诊断到 PoC 验证验收',c:'这本书以「价值优先」为核心，从业务现场诊断、场景挖掘、问题拆解入手，讲 DIVE 求解方法、RAG 与智能体工程实践、PoC 验证验收、数据合规与治理，并配制造业和电商营销出海两个实战案例。',b:'bing',loc:'百度百科词条「内容简介」「目录」（ISBN 9787302729556）',layer:2,kind:'框架',ver:'exact',src:'https://baike.baidu.com/item/%E5%89%8D%E6%B2%BF%E9%83%A8%E7%BD%B2%E5%B7%A5%E7%A8%8B%E5%B8%88/69623981'},
{t:'七篇结构与工具包：认知 / 能力 / 方法 / 技术 / 交付 / 案例 / 成长',c:'附七类可即用资源：FDE 能力自测表、客户访谈模板、AI 项目需求分析模板、Demo 设计模板、企业 AI 落地检查清单、FDE 面试题库 60 题、术语表 75 词。对新手的价值是：可以直接拿模板练，不用自己从零设计表格。',b:'fan2',loc:'微信公众号书评「附录工具包」逐项列举',layer:0,kind:'工具',ver:'exact',src:'https://mp.weixin.qq.com/s?__biz=MjM5Njc0MjIwMA==&mid=2649844760&idx=1&sn=92301ec9df9b14ff0931312ca1ac9b6b'},
/* 2026-12 增量：FDE实战手记（高承实） */
{t:'需求是冰山：说出来的只是一角',c:'客户开口讲的需求，是他脑子里已有方案的描述，不是问题本身。书里把需求比作冰山，浮在水面的一句「我们要个 AI 客服」下面压着流程、人、责任归属。做法是把客户嘴里的动词翻成场景和业务结果；翻不出来就先做个能点的最小原型，让客户点一下，比开十次访谈管用。',b:'shouji',loc:'第一章 三「需求是冰山，说出来的只是一角」；第四章「业务方说出的需求，往往不是真正的问题」',layer:1,kind:'方法',ver:'exact',src:'https://www.5188day.com/bookDetail/6ad142e10a0aaaf7c9393bbc'},
{t:'技术只占三成，剩下七成是人心',c:'AI 项目翻车多数不是算法不行，是没人用、没人认账、没人愿意为自己那条流程改习惯。所以 FDE 的一天是「七成时间在听和看，三成时间在动手」。判断一个项目健不健康，先看业务方愿不愿意为它改工作方式，而不是先看模型跑分。',b:'shouji',loc:'第三章「FDE的一天：七成时间在听和看，三成时间在动手」；第六章「技术只占三成，剩下七成是人心」',layer:0,kind:'认知',ver:'exact',src:'https://www.5188day.com/bookDetail/6ad142e10a0aaaf7c9393bbc'},
{t:'先滚雪球，别放卫星：一个项目从进场到运转完整走一遍',c:'落地节奏不是一次上线一个大系统，而是小步快跑、每一步都有可验证的结果。第七章把「进场→诊断→试点→推广→移交」整条路径完整走了一遍，番外再用工厂排产、政务热线、连锁餐饮、医院等十个行业检验这套方法可不可以迁移。每章末尾配「工具箱」，拿来即用。',b:'shouji',loc:'第五章「先滚雪球，别放卫星：小步快跑的落地节奏」；第七章「一个AI项目从进场到运转：完整走一遍」；番外「十个行业的落地笔记」',layer:3,kind:'框架',ver:'exact',src:'https://www.5188day.com/bookDetail/6ad142e10a0aaaf7c9393bbc'},
/* 2026-12 增量：人机共舞（李思涵 / 吴晓波 / 姚滨晖） */
{t:'组织最小运行单元从「岗位+流程」变成「人+智能体+数据流」',c:'过去企业按岗位分工、按流程协作；AI 进来之后，一件能独立跑起来的事，最小单元是「一个人 + 几个智能体 + 一条数据流」。这句话改的是组织设计的前提：不要再问这个岗位该配几个人，要问这件事该由谁带着哪些智能体、接哪条数据流完成。',b:'renji',loc:'第1章「认知重启：AI驱动制造业的范式转变」1.3「以人为本的AI战略变革」（第25页起）',layer:3,kind:'认知',ver:'exact',src:'https://item.winxuan.com/1204604394'},
{t:'四大支点：转型落地的关键抓手',c:'书里把「以人为本的数智进化」落到四个可操作的支点上，配战略蓝图矩阵和场景地图一起用。场景不按技术分类，而按在价值链上的位置分，作者提出从「微笑曲线」走向「彩虹曲线」——用户也参与价值创造。对 FDE 的用处是：跟客户高层讲落地路径时，手里有一张能对齐语言的图。',b:'renji',loc:'第4章「落地路径：企业AI转型的系统工程」4.2「四大支点：转型落地的关键抓手」（第131页）；第3章「场景地图」（第88页）',layer:3,kind:'框架',ver:'exact',src:'https://item.winxuan.com/1204604394'}
];

const LAYERS=[
{n:'第一层 · 现场发现',d:'去了现场别急着记需求。先看人怎么干活、什么时候绕开系统用 Excel；访谈不引导，把听到的话分成事实 / 判断 / 诉求。第一层功夫不够，后面全是空的。',b:['momtest','crucial']},
{n:'第二层 · 价值诊断',d:'会做不等于该做。先问基线：现在多久、多少钱、错多少。没有基线，后面所有 ROI 都是编的；跟老板别讲架构，讲这三个数。',b:['pyramid','leanana','pricing']},
{n:'第三层 · 系统与流程',d:'客户给你的流程十有八九本身就是坏的，照原样写成代码只是让错误跑得更快。找所有人都在等的节点，先问能不能删。',b:['systems','goal','reeng']},
{n:'第四层 · 领域建模与工程',d:'把业务语言变成稳定的软件边界：先做领域词汇表让业务方签字；再往下是状态机和补偿。这层作者卡了两年，看书补不上，只能靠项目砸。',b:['ddd','ddia','evol']},
{n:'第五层 · AI 原生交付',d:'难的是接受 AI 不稳定。先攒五十条黄金测试集再谈演示，记五个数；工具分只读和会动手的；降级路径提前想好。',b:['aieng','dmls','genpat','llmhand']}
];
