# -*- coding: utf-8 -*-
# 批量问答小工具（离线演示版）——读代码第 10 次 · 第 3 级
# 真实项目里 call_once() 会发网络请求；这里用 FAKE_REPLIES 模拟返回，不联网、不花钱
# 只用已学写法：变量、if、for、while、list、dict、函数、f-string、time.sleep

import time

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-flash"
MAX_TOKENS = 300
SYSTEM_TEXT = "你是一个简洁的中文助手，回答不超过两句话。"

# 模拟服务器返回：第 1 条是 429 限流，第 2 条是正常 200，第 3 条正常，第 4 条 401
FAKE_REPLIES = [
    {"status_code": 429, "data": None},
    {"status_code": 200, "data": {
        "choices": [{"message": {"role": "assistant", "content": "1+1等于2。"}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 40, "completion_tokens": 41, "total_tokens": 81},
    }},
    {"status_code": 200, "data": {
        "choices": [{"message": {"role": "assistant", "content": "FDE 是驻在客户现场把 AI 落地的工程师。"}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 60, "completion_tokens": 50, "total_tokens": 110},
    }},
    {"status_code": 401, "data": None},
]


def build_headers(key):
    # 拼请求头：Authorization 带 Key，Content-Type 说明正文是 JSON
    return {
        "Authorization": "Bearer " + key,
        "Content-Type": "application/json",
    }


def build_body(messages, max_tokens=MAX_TOKENS):
    # 拼请求体：模型名、聊天记录、最多输出 token 数
    return {
        "model": MODEL,
        "messages": messages,
        "max_tokens": max_tokens,
    }


def build_messages(system_text, question):
    # 构造一轮对话的 messages：system 一条 + user 一条
    return [
        {"role": "system", "content": system_text},
        {"role": "user", "content": question},
    ]


def parse_answer(data):
    # 从成功返回里取 choices[0].message.content；空数据返回空字符串
    if data is None:
        return ""
    choices = data["choices"]
    if not choices:
        return ""
    message = choices[0]["message"]
    return message["content"]


def parse_usage(data):
    # 取输入/输出 token；空数据返回 (0, 0)
    if data is None:
        return 0, 0
    usage = data["usage"]
    return usage["prompt_tokens"], usage["completion_tokens"]


def retryable(status_code):
    # 429 限流、5xx 服务端错误可以重试；401/402 这类不能重试
    if status_code == 429:
        return True
    if status_code >= 500:
        return True
    return False


def call_once(body, headers, fake_index):
    # 演示模式：不联网，从 FAKE_REPLIES 按顺序取一条模拟返回
    # 真实项目里这里换成 requests.post(API_URL, headers=headers, json=body, timeout=20)
    reply = FAKE_REPLIES[fake_index]
    return reply, fake_index + 1


def call_with_retry(body, headers, fake_index, max_retries=1):
    # 调一次；可重试错误最多再试 max_retries 次；返回 (reply, 新的 fake_index)
    attempt = 0
    while attempt <= max_retries:
        reply, fake_index = call_once(body, headers, fake_index)
        status = reply["status_code"]
        if status == 200:
            return reply, fake_index
        if not retryable(status):
            print("  不可重试的状态码：", status)
            return None, fake_index
        attempt = attempt + 1
        if attempt <= max_retries:
            print("  第", attempt, "次失败（", status, "），准备重试")
            time.sleep(0.1)
            continue
        return None, fake_index
    return None, fake_index


def answer_one(system_text, question, key, fake_index):
    # 把一个问题问完：拼 headers/messages/body -> 调用（带重试）-> 解析回答与 token
    messages = build_messages(system_text, question)
    body = build_body(messages)
    headers = build_headers(key)
    reply, fake_index = call_with_retry(body, headers, fake_index)
    if reply is None:
        result = {
            "question": question,
            "ok": False,
            "answer": "",
            "prompt_tokens": 0,
            "completion_tokens": 0,
        }
        return result, fake_index
    data = reply["data"]
    answer = parse_answer(data)
    prompt_tokens, completion_tokens = parse_usage(data)
    result = {
        "question": question,
        "ok": True,
        "answer": answer,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
    }
    return result, fake_index


def run_demo(questions):
    # 依次问所有问题，返回 (结果列表, 最后用到的 fake_index)
    results = []
    fake_index = 0
    for q in questions:
        print("问：", q)
        result, fake_index = answer_one(SYSTEM_TEXT, q, "sk-test", fake_index)
        if result["ok"]:
            print("答：", result["answer"])
        else:
            print("答：失败")
        results.append(result)
        print("---")
    return results, fake_index


def build_summary(results):
    # 统计成功/失败、输入输出 token 合计
    summary = {
        "count": 0,
        "ok": 0,
        "failed": 0,
        "prompt_tokens": 0,
        "completion_tokens": 0,
    }
    for item in results:
        summary["count"] += 1
        if item["ok"]:
            summary["ok"] += 1
            summary["prompt_tokens"] += item["prompt_tokens"]
            summary["completion_tokens"] += item["completion_tokens"]
        else:
            summary["failed"] += 1
    return summary


def print_summary(summary):
    # 打印汇总
    print("=== 批量问答摘要 ===")
    print("总题数：", summary["count"])
    print("成功：", summary["ok"], "｜失败：", summary["failed"])
    print("输入 token 合计：", summary["prompt_tokens"])
    print("输出 token 合计：", summary["completion_tokens"])


def main():
    questions = [
        "用一句话回答：1+1等于几？",
        "用一句话解释什么是FDE。",
        "你是哪个模型？",
    ]
    results, fake_index = run_demo(questions)
    print()
    print_summary(build_summary(results))
    print("用掉的模拟返回条数：", fake_index)


if __name__ == "__main__":
    main()
