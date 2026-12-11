### A2
- 错在：headers的内容写在body，body则相反
- headers 管什么、body 管什么：headers可以理解为此次请求附带的说明，就是告诉你接下来的东西要用json去拆包
body是要处理的数据。说的是json.stringify是把js对象转成json字符串
- 改正后：

```javascript
fetch("/books", {
  method:  "POST",
  headers:  { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "新书", price: 39 })
})
```

### B1
- a是str，值是“12”
- b是int，值是 12
- c是float，值是 12.0
- d是str，值是 1212
- e是float，值是4.0

### C1
老实说要搭配环境才能看得出来。第四行，我认为是第一个占位符写错了。fenlei是收的参数，不是表的列表。你这个题出的有问题。你都没有给我表的数据，我怎么知道你是凭空写一个文件还是放在某个文件？
默认题目改法：
```python
    "SELECT id, name FROM items WHERE category = ? LIMIT ? OFFSET ?",
    (fenlei, PAGE_SIZE, offset),

```