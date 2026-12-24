// quiz_03_bug.js —— 阶段小测 3 · 找 bug 题（对应第 9 周「页面调接口」）
//
// 背景：页面上有个「添加便签」按钮，点击后调用下面的 addNote：
//       addNote("买牛奶", "低脂")
// 后端是上一题写的那两个接口（POST /notes 的 Pydantic 模型只认 title、content 两个字段，
// 并且请求体必须是合法 JSON）。
//
// 现象：点按钮后浏览器控制台报错，服务器返回 422
//       （422 是 FastAPI 自动回的状态码，意思是「请求体解析不了 / 字段对不上」，读作 four-two-two）。
//
// 任务：这段代码里有 2 处错。指出错在哪一行、原因是什么、分别改成什么，并写出改好的完整函数。
//       不用真跑；文字说清即可。

async function addNote(title, content) {
  const data = { name: title, text: content };
  const response = await fetch("/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  return await response.json();
}
