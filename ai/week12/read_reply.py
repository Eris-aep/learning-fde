import os, requests

key = os.environ.get("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": "Bearer " + key,
    "Content-Type": "application/json",
}
body = {
    "model": "deepseek-flash",
    "messages": [{"role": "user", "content": "用一句话回答：1+1等于几？"}],
    "max_tokens": 300,
}

resp = requests.post(url, headers=headers, json=body, timeout=20)
data = resp.json()
print("回答：", data["choices"][0]["message"]["content"])
print("结束原因：", data["choices"][0]["finish_reason"])
print("推理内容：", data["choices"][0]["message"]["reasoning_content"])
print("输入 token：", data["usage"]["prompt_tokens"])
print("输出 token：", data["usage"]["completion_tokens"])
print("总 token：", data["usage"]["total_tokens"])