## 函数介绍
| 函数名 | 作用 |
|---|---|
| connect | 收常量DB_PATH，连接或者新建数据库，新建表items 返回连接对象
| add_item | 收五个参数 往表中插入一条数据，数据的各项值来自收的五个参数，返回 true
| count_items | 收连接对象。统计表一共有几行，并返回值
| list_items | 收连接对象、分类（默认 None 表示不筛）、页码（默认 1）；算出跳过条数 offset = (page - 1) * PAGE_SIZE，取一页最多 5 条，返回列表
| total_value | 收连接对象；遍历所有商品，把「单价 × 库存」累加，返回库存总金额
| low_stock | 收连接对象，设置门槛值默认值为5。用变量接住库存少于5的商品名称+具体数量。返回数据
| search_items | 收连接对象和关键字 keyword；按名字模糊搜索（LIKE %关键字%），返回 id / name / stock 三列，可能多条
| print_rows | 收一批数据行（rows），逐行打印；空的时候打印「（没有数据）」
| seed | 收连接对象。给变量赋值列表，共8条数据。遍历列表内容，调用函数add_item把8条数据插入items表中。
| main | 不收任何，把上面创建的所有函数统一调用，经过if判断用户输入的参数数量和值调用对应函数

## bug 改前 + 改后
```
offset = page * PAGE_SIZE           #改前
offset = (page - 1) * PAGE_SIZE     #改后
```

## bug 说明
- 现象：第一页显示不全
- 原因：页面跳过值算法错误
- 改哪一行：40行
- 怎么改：
```
offset = (page - 1) * PAGE_SIZE
```