// 接口约定（后端已写好，不用改）：
//   POST /scores  请求体 JSON：{"name": "张三", "score": 90}
//   正常 → 200，返回 {"ok": true}
//   请求体解析不了 或 字段对不上 → 422
//
// 现象：点“登记成绩”按钮，浏览器控制台没报错，但服务器回的是 422。
// 这个 addScore 函数里有 2 处写错（其余行都对）。

async function addScore(name, score) {
  const data = { name: name, score: score };
  const response = await fetch("/scores", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  return await response.json();
}
