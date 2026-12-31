import os, requests

key = os.environ.get("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": "Bearer " + key,
    "Content-Type": "application/json",
}
messages = [
    {"role": "system", "content": "你是一个简洁的中文助手，回答不超过两句话。"}
]
questions = [
    "我叫小明，请记住我的名字。",
    "我叫什么名字？",
    "用一句话解释什么是FDE",
]
for q in questions:
    messages.append({"role": "user", "content": q})
    body =  {
        "model": "deepseek-flash",
        "messages": messages,
        "max_tokens": 300,
    }
    resp = requests.post(url, headers=headers, json=body, timeout=20)
    data = resp.json()
    answer = data["choices"][0]["message"]["content"]
    print("问：", q)
    print("答：", answer)
    messages.append({"role": "assistant", "content": answer})
    print("---")