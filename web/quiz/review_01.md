## web/quiz/blind_03.py
- 多余的代码：  
1. 问题：  
第2行和每个函数的装饰器。写了但实际根本没用上。  
改法：  
删除相关即可

2. 问题：  
71行。打印成了数组，题目只要平均分  
改法：  
```python
print(students_pj())
```

3. 问题：  
第8行，自定义类没用上
改法：  
删除相关即可

4. 问题：  
第37行。多用了一个列表  
改法：  
```python
def students_cx():
    rows = conn.execute("SELECT * FROM students").fetchall()
    return rows
```
- 没处理的边界:  
1. 问题：  
第74行。函数的第二个参数不是int。输入会让它崩，或者算出错的结果。  
改法：  
```python
print(students_jf(sys.argv[2],int(sys.argv[3])))
```
2. 问题：  
第58行。后面没带够参数，访问 sys.argv[2] / sys.argv[3] 会直接 IndexError 崩溃
改法：  
似乎没教过

- 函数分工	:  
1. 问题：  
第12行。赋值conn  
改法：  
不改，我觉得这样写也没啥。本来就对且方便

2. 问题：  
第29行定义不对，是改分而不是加分  
改法：  
```python
conn.execute("UPDATE students SET score = score + ? WHERE name = ?",(fs,mz))
```
- 命名与提示
1. 问题：  
第59行，提示不正确。套用了别的文件的内容  
改法：  
```python
print("用法：python blind_03.py [add 'name' 'score'|list|avg]")
```

## web/quiz/blind_04.py
- 多余的代码：  
我认为没有

- 没处理的边界:  
1. 问题：  
第38行。函数的第二个参数不是int。输入会让它崩，或者算出错的结果。  
改法：  
```python
if command == "add":
        mz = sys.argv[2]
        hm = int(sys.argv[3])
        print(insert(mz, hm))
```
2. 问题：  
第30行。后面没带够参数，访问 sys.argv[2] / sys.argv[3] 会直接 IndexError 崩溃
改法：  
似乎没教过

- 函数分工	:  
1. 问题：  
第4行。赋值conn  
改法：  
不改，我觉得这样写也没啥。本来就对且方便

- 命名与提示  
我认为没有