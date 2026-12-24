// quiz_03_retry.js —— 小测 3 补测 · 找 bug 题（同类新题：页面 fetch 调接口）
//
// 页面上有个「记一笔」按钮，点击后调用下面的 addScore：
//       addScore("张三", 85)
//
// 后端接口要求：
//   - 路径 /scores，只接受 POST
//   - 请求体是 JSON，字段固定为 {"name": "张三", "score": 85}
//   - 成功返回 {"ok": true}
//
// 现象：点按钮就失败——浏览器控制台报错，请求根本没发出去（或服务器 422）。
//
// 任务：这段代码里有 2 处错。指出错在哪一行、原因是什么、分别改成什么，并写出改好的完整函数。
//       不用真跑，看代码说清即可。

async function addScore(name, score) {
  const response = await fetch("/scores", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: name, score: score })
  });
  return await response.json();
}
