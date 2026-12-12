## 8个函数

| 函数 | 作用 |
|---|---|
| load_lines | 尝试读文件，存在返回数据，不存在打印提示且返回空列表 |
| split_line | 按空白切成多段，段数不足 7 段就返回 None |
| count_by_ip | 通过ip统计数量 |
| count_by_status | 通过状态统计数量 |
| slow_requests | 找出耗时超过100毫秒的请求 |
| print_table | 收标题、技术字典两个参数：然后逐行打印「键 -> 次数」 |
| report | 生成汇总报告 |
| main | 根据用户指令调用对用函数 |

## 找一个bug
第35行。
- 原因：因为字典内若没有键，则默认值是1，可外面还加了1，最终就会多统计一个。  

改前：
```
counts[ip] = counts.get(ip, 1) + 1
```
改后：
```
counts[ip] = counts.get(ip, 0) + 1
```

## 