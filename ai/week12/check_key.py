import os

key = os.environ.get("DEEPSEEK_API_KEY")
if key is None:
    print("没读到 Key：确认已 setx，且重开了终端")
else:
    print("已读到 Key，长度：", len(key))