# 结构题（4 问）

- main调用了run_demo，answer_one拿到拿到哪两个返回值两个返回值。最后打印了：1.用掉的模拟返回条数 2.批量问答摘要 3.总题数 4.成功和失败数 5.输入 token 合计 6.输出 token 合计

- 首先调用函数run_demo，遍历问题后调用函数answer_one再同时构造一轮对话(build_messages)、拼请求头(build_headers)、请求体(build_body)。然后调用函数call_with_retry。再调用函数parse_answer取答案和parse_usage取token消耗。最终返回“result”

-  输入/输出 token、模型答案、问题、是否成功。（我真不知道哪里来的第6个）

- 200时，正常结束函数返回reply, fake_index。401时，打印不可重试的状态码：401，返回None和fake_index。429时，打印第 1 次失败（ 429 ），准备重试并且等待0.1秒然后退出循环后返回None和fake_index

# 找 bug
| 第 X 行 | 为什么错 | 怎么改 |
|---|---|---|
| 103 | break跳出循环了 | 改成continue，使其进行重试 |

# 修复后的代码块
```python
def call_with_retry(body, headers, fake_index, max_retries=1):
    # 调一次；可重试错误最多再试 max_retries 次；返回 (reply, 新的 fake_index)
    attempt = 0
    while attempt <= max_retries:
        reply, fake_index = call_once(body, headers, fake_index)
        status = reply["status_code"]
        if status == 200:
            return reply, fake_index
        if not retryable(status):
            print("  不可重试的状态码：", status)
            return None, fake_index
        attempt = attempt + 1
        if attempt <= max_retries:
            print("  第", attempt, "次失败（", status, "），准备重试")
            time.sleep(0.1)
            continue
        return None, fake_index
    return None, fake_index
```