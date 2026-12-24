- 错在71行
- 因为：
```python
days[date] = minutes
```
 没有正确叠加只是遍历覆盖

- 如何改：
```python
def minutes_by_day(records):
    days = {}
    for rec in records:
        date = rec[0]
        minutes = rec[3]
        days[date] = days.get(date, 0) + minutes
    return days
```