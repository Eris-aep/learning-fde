# 任务三件

## 读懂结构：
| 函数 | 作用 |
|---|---|
| parse_line | 根据参数下标赋值变量 参数字段不少于3 数量和单价不能是负数 值错误返回空 无异常返回包含三个键的字典 |
| load_order | 判断文件是否存在、文件数据去除空格后是否为空或下标0是# 。 调用函数parse_line解析数据，数据为空打印提示，否则打印数据进列表items。最后返回列表|
| add_item | 添加函数 但没被调用过 不知道他的意义是什么 |
| find_item | 查找商品 满足条件返回相关数据 不满足返回空 |
| validate_order | 验证订单是否有效 不准为空、数量和价格需符合条件 否则都返回false 不满足任何if 返回true |
| subtotal | 统计购物车并返回总金额 |
| apply_discount | 满减规则 判断总价值进行相应的满减操作 |
| shipping_fee | 总金额大于99元免运费 否则支付8元运费 |
| most_expensive | 获取最高价 值不能为空 变量为列表第一项数据 遍历比较得到最高 |
| checkout | 调用三个函数计算总价值、运费、满减值分别用变量接住 返回列表创建内含7个键的字典 |
| print_items | 整理并打印购物车数据 判断收的函数是否为空，为空打印提示 |
| print_receipt | 打印详细购物小票 |
| main | 判断命令参数数量 调用所需函数 |

## 找 1 个 bug：
函数：  
apply_discount  
哪一行：  
80和82  
为什么：  
只写了大于不包含200和100本身  
怎么改：  
```python
def apply_discount(amount):
    if amount >= DISCOUNT_2:
        return amount - DISCOUNT_2_AMOUNT
    if amount >= DISCOUNT_1:
        return amount - DISCOUNT_1_AMOUNT
    return amount
```

## 加 1 个小功能：  
```python
def total_qty(items):
    qty = 0
    for item in items:
        qty = qty + int(item["qty"])
    return qty
```
