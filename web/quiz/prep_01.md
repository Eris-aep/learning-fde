# 找bug
1.DELETE /notes/{note_id}：
- 错在：最新保存的文件56行和52～54行
- 因为：没有加conn.commit等于执行了但没签名登记。第二就是少了防御性编程
- 改好的
```python
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    cursor = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code= 404,detail= "id 不存在")
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    return {"ok": True}
```

