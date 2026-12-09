# 阶段 2 · Web 开发

阶段 2（2026-11 起，共 7 周）的内容放在这里：`web/day01/`、`web/day02/`……

## 约定

- 每天一个 `dayXX` 目录，与阶段 1 的 `python/dayXX` 并列；
- 运行方式：在仓库根目录执行 `python web/day01/xxx.py`；
- 阶段 2 的读代码素材放 `web/reading/`，与 `python/reading/` 分开，避免混在一起；
- 阶段 1 的内容不再改动，只作为参考。

## 阶段 1 遗留

阶段 1 的四项能力（读代码、审代码、异常处理、工具化交付）会在阶段 2 里继续用，遇到问题回 `python/` 里翻旧代码即可。

## 阶段 2 · 待办应用： 怎么调这个接口

### 启动

```bash
cd web/day08
python -m uvicorn main:app --reload
```

浏览器打开 <http://127.0.0.1:8000/docs>

![接口文档](day08/docs.png)

### 四个接口

| 方法 | 地址 | 作用 |
|---|---|---|
| GET | /todos | 查全部待办 |
| POST | /todos | 新增一条（JSON：{"text": "..."}） |
| POST | /todos/{id}/done | 标记完成 |
| DELETE | /todos/{id} | 删除一条 |

### 6 条冒烟测试（每次改完代码照着跑一遍）

| # | 步骤 | 期望 | 实际 |
|---|---|---|---|
| 1 | 打开 /docs | 四个接口都列出 | 四个接口都列出 |
| 2 | GET /todos | 200，返回待办列表 | 200，返回待办列表 |
| 3 | POST /todos 提交 {"text":"冒烟测试"} | 200，返回 {"ok":true} | 200，返回 {"ok":true} |
| 4 | POST /todos 提交 {"text":"   "} | 400，detail 提示不能为空 | 400，detail 提示不能为空 |
| 5 | DELETE /todos/999999 | 404，detail 提示不存在 | 404，detail 提示不存在 |
| 6 | POST /todos/ {todo_id} /done | 404，detail 提示待办不存在 | 404，detail 提示待办不存在|

> 分支练习：这行是在 feature-readme 分支上加的。

---

## 部署：从零到上线（本机版）

| # | 做什么 | 做对了长什么样 |
|---|---|---|
| 1 | 确认 Python | 输出 3.14.x |
| 2 | 进 day08 目录 | 提示符末尾是 day08 |
| 3 | 后台启动 | 命令立刻返回、不卡住 |
| 4 | 确认监听 | 看到 `0.0.0.0:8000  LISTENING` |
| 5 | 访问 /docs | 四个接口都列出 |
| 6 | 看日志 | 每次访问多一行 |
| 7 | 停止 | 端口消失 |
| 8 | 恢复 | 重做第 3、4、5 步 |

具体命令（依次执行）：

```powershell
E:\python\BT\python.exe --version
cd E:\网页\学习FDE\web\day08
Start-Process -FilePath "E:\python\BT\python.exe" `
  -ArgumentList "-m","uvicorn","main:app","--host","0.0.0.0","--port","8000","--log-level","warning" `
  -WorkingDirectory "E:\网页\学习FDE\web\day08"
netstat -ano | findstr :8000
Get-Content app.log -Tail 20 -Wait
Stop-Process -Id <把这里的PID换掉> -Force
```

## 排障记录

### 故障 1：端口被占用

- **现象**：

  ```text
  ERROR:    [Errno 10048] error while attempting to bind on address ('0.0.0.0', 8000): [winerror 10048] 通常每个套接字地址(协议/网络地址/端口)只允许使用一次。
  ```

- **原因**：8000 端口已经被另一个进程占着。
- **怎么查**：

  ```powershell
  netstat -ano | findstr :8000
  ```

  最后一列数字就是占用者的 PID。
- **怎么修**：要么停掉它，要么换端口

  ```powershell
  Stop-Process -Id <刚才查到的PID> -Force
  E:\python\BT\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8001
  ```

### 故障 2：目录不对，找不到 main

- **现象**（终端报这行后直接退出）：

  ```text
  ERROR:    Error loading ASGI app. Could not import module "main".
  ```

- **原因**：`main` 指的是 `main.py`，这个文件只存在于 `web/day08/` 里。在别的目录启动，程序就找不到它。用 `Start-Process` 启动时，决定程序在哪个目录跑的是 `-WorkingDirectory` 参数，不是当前终端所在的目录。
- **怎么查**：看当前目录里有没有这个文件

  ```powershell
  ls main.py
  ```

  报「找不到路径」，就证明站错目录了。
- **怎么修**：

  ```powershell
  cd E:\网页\学习FDE\web\day08
  ```

  再用第 3 步的命令重新启动。

### 故障 3：手机打不开，但本机能打开

- **现象**（没有任何 ERROR，只有这一行）：

  ```text
  INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
  ```

  本机浏览器能打开，手机连同一个 WiFi 却打不开。
- **原因**：`127.0.0.1` 只监听本机；要让别的设备进来，必须监听 `0.0.0.0`。
- **怎么查**：

  ```powershell
  netstat -ano | findstr :8001
  ```

  返回的地址是 `127.0.0.1:8001`，说明只监听本机；是 `0.0.0.0:8001` 才算对外。
- **怎么修**：把 `--host` 后面的参数改成 `0.0.0.0`，别写错

  ```powershell
  E:\python\BT\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8001
  ```
