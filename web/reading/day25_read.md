# 四个编号问题 ​：
- day25_read.py <日志文件> [summary | list | failures]
 list是print_lsit、failures是print_failures、summary是print_summary

- 3个：load_records、build_summary、parse_record、get_message、get_finish_reason 、get_usage、estimate_cost、print_summary

- 状态码，错误信息，耗时，输出、输入token数，是否被截断

- 状态值为200且消息字段内容是否为none、truncated 判断的是 finish_reason 是否为length

# bug 三栏表格：
| 第X行 | 为什么错 | 怎么改 |
|---|---|---|
| 99 | 原代码两次用的都是输入价格、改法：后面需要用输出的收费标准 | 将第二个  PRICE_IN_PER_M  替换成  PRICE_OUT_PER_M   |
### 修复代码块：
```python
def estimate_cost(prompt_tokens, completion_tokens):
    # 费用 = 输入 token × 输入单价 + 输出 token × 输出单价（单价按每百万 token）
    return (prompt_tokens * PRICE_IN_PER_M + completion_tokens * PRICE_OUT_PER_M) / 1000000
```

### 实跑输出：
```
=== LLM 调用摘要 ===
总条数： 6
成功： 4 ｜失败： 2 ｜截断： 1
成功率： 66.7%  
输入 token 合计： 270
输出 token 合计： 476
平均耗时： 5.32 秒
估算总费用： 0.002174 元
```