# 找 bug
- 错在哪两行（写行号）
13、14
- 每处什么原因
headers：原本的代码是告诉后端这是个纯文本格式，但我们需要返回的是键对值。
body:无法接收js对象，所以要转成文本格式
- 分别改成什么
```js
headers: { "Content-Type": "application/json" },
body: JSON.stringify(data)
```
- 改好的完整 addScore 函数（放在代码块里，注意围栏闭合）
```js
async function addScore(name, score) {
  const data = { name: name, score: score };
  const response = await fetch("/scores", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  return await response.json();
}
```