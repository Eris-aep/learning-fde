# 补测
- 错在哪两行  
18和19
- 每处什么原因  
1.请求错误，应该用POST,因为操作是增  
2.header告知类型错，原是纯文本，application/json才是键对值
- 分别改成什么
```js
method: "POST",
```
```js
headers: { "Content-Type": "application/json" },
```
- 改好的完整 addScore 函数（放进代码块）
```js
async function addScore(name, score) {
  const response = await fetch("/scores", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: name, score: score })
  });
  return await response.json();
}
```