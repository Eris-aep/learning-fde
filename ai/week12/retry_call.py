import  os, requests, time

key = os.environ.get("DEEPSEEK_API_KEY")
# key = "sk-wrong"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": "Bearer " +  key,
    "Content-Type": "application/json",
}
body = {
    "model": "deepseek-flash",
    "messages": [{"role": "user", "content": "用一句话回答：1+1等于几？"}],
    "max_tokens": 300,
}

answer = None
for attempt in range(2):
    try:
        resp = requests.post(url, headers=headers, json=body, timeout=20)
    except requests.exceptions.RequestException:
        print("第", attempt + 1, "次请求失败：网络异常或超时")
        if attempt == 0:
            time.sleep(2)
        continue

    if resp.status_code == 200:
        data = resp.json()
        answer = data["choices"][0]["message"]["content"]
        break
    if resp.status_code == 401:
        print("Key 不对或没带：请检查 DEEPSEEK_API_KEY")
        break
    if resp.status_code == 402:                                                                 
        print("账户余额不足：去 DeepSeek 开放平台看一下余额")
        break
    if resp.status_code == 429:
        print("被限流了（429）：等一会儿再试")
    else:
        print("请求失败：状态码", resp.status_code)
    if attempt == 0:
        time.sleep(2)

if answer is None:
    print("这次没拿到回答")
else:
    print("回答：", answer)