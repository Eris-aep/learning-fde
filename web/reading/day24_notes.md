# 任务三件

## 读懂结构：
| 函数 | 作用 |
|---|---|
| parse_line | 判断数据字段数量是否为3和是否下标0格式是完整年月日格式 不为3或非日期格式返回空 判断页数值格式为int 否则返回空。页数必须大于 0 否则返回空 不满足任何if返回带三个键的字典 |
| load_records | 尝试读参数文件 如果无数据/数据开头是“#”则重新循环。用变量接住调用函数解析后的数据，如果数据为空打印提示并重新循环 不满足任何if将解析好的数据添加进函数内新建列表。如果读不到文件则打印提示并返回列表 |
| total_pages | 统计所有数据总共的页数 |
| pages_by_day | 统计所有日期的页数 返回字典 |
| pages_by_book | 统计所有书的页数 返回字典 |
| count_days | 统计打卡了几天：把每条记录的日期收集进字典去重，返回「不同日期」的个数（原文件版本写错，见下方 bug） |
| busiest_day | 没有数据返回空，遍历所有日期和页数，如果页数>-1则记录当前页数，后续每当超过最高页数就替换新的数据。返回最高阅读量的某日 |
| top_book | 没有数据返回空，遍历所有书名和页数，如果页数>-1则记录当前页数，后续每当超过最高页数就替换新的数据。返回最高页数的某本书 |
| build_summary | 如果没有数据返回空，调用函数分别用变量接住。返回带有这些变量的字典。构建摘要架构 |
| print_records | 打印加载好的数据，如果无数据返回空 有数据遍历打印 |
| print_table | 收统计类型和统计，统计数据为空则打印提示 不满足if打印统计类型遍历数据打印 |
| print_summary | 没有数据返回空，打印摘要 |
| main | 判断命令是否合规。通过判断文件后的参数，调用对应的函数。 |

## 找 1 个 bug(现象 / 原因 / 改哪一行 / 怎么改)：
现象：  
摘要里「打卡天数」和「日均页数」与数据对不上。  
原因：  
count_days 用 len(records) 数的是记录条数（12），不是不同日期的个数；同一天读两本书会产生两条记录（12-01、12-06 各两条），被当成两天，所以「打卡天数」偏大、「日均页数」被拉低（正确应为 10 天、31.2 页）。  
改哪一行：  
从第68行开始  
改前：  
```python
def count_days(records):
    return len(records)
```

怎么改：  
```python
def count_days(records):
    zongtianshu = {}
    
    for ts in records:
        gts = ts["day"]
        zongtianshu[gts] = zongtianshu.get(gts,0) + 1
    return len(zongtianshu)
```

## 加 1 个小功能：  
```python
def select_shu(records, shuming):
    result = []
    total = 0
    for rec in records:
        if rec["book"] == shuming:
            result.append(rec)
            total = total + rec["pages"]
    
    if not result:
        return print("没有找到这本书的记录")

    print(shuming, "的记录：")
    for rec in result:
        print(" ",rec['day'], rec['pages'], "页")
    print(f"合计：{total}页")
```
