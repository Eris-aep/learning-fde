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
print("状态码：", resp.status_code)
print(resp.text)