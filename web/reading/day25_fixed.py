# -*- coding: utf-8 -*-
# LLM 调用日志统计工具（读代码第 9 次 · 第 3 级）
# 每条日志一行 JSON：question / status / elapsed / error / response
# 用法：python day25_read.py <日志文件> [summary | list | failures]

import json
import sys

PRICE_IN_PER_M = 1.0   # 输入单价：元 / 每百万 token（空闲时段）
PRICE_OUT_PER_M = 4.0  # 输出单价：元 / 每百万 token（空闲时段）


def load_records(path):
    # 读 JSONL 文件，一行解析成一条字典；空行跳过，坏行跳过
    records = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    records.append(json.loads(line))
                except ValueError:
                    continue
    except FileNotFoundError:
        print("找不到日志文件：", path)
    return records


def get_message(record):
    # 从原始返回里取 message 字典；取不到返回 None
    response = record.get("response")
    if not isinstance(response, dict):
        return None
    choices = response.get("choices")
    if not isinstance(choices, list) or not choices:
        return None
    first = choices[0]
    if not isinstance(first, dict):
        return None
    message = first.get("message")
    if not isinstance(message, dict):
        return None
    return message


def get_finish_reason(record):
    # 取结束原因：stop 正常结束，length 被截断
    response = record.get("response")
    if not isinstance(response, dict):
        return ""
    choices = response.get("choices") or []
    if not choices or not isinstance(choices[0], dict):
        return ""
    return choices[0].get("finish_reason") or ""


def get_usage(record):
    # 返回 (prompt_tokens, completion_tokens)，缺失按 0 算
    response = record.get("response")
    if not isinstance(response, dict):
        return 0, 0
    usage = response.get("usage")
    if not isinstance(usage, dict):
        return 0, 0
    prompt_tokens = int(usage.get("prompt_tokens") or 0)
    completion_tokens = int(usage.get("completion_tokens") or 0)
    return prompt_tokens, completion_tokens


def parse_record(record):
    # 把一条原始日志整理成统一结构
    status = record.get("status")
    message = get_message(record)
    answer = ""
    if message is not None:
        answer = (message.get("content") or "").strip()
    finish_reason = get_finish_reason(record)
    prompt_tokens, completion_tokens = get_usage(record)
    ok = status == 200 and message is not None
    truncated = finish_reason == "length"
    return {
        "question": record.get("question", ""),
        "ok": ok,
        "truncated": truncated,
        "answer": answer,
        "finish_reason": finish_reason,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "elapsed": record.get("elapsed") or 0,
        "error": record.get("error") or "",
        "status": status,
    }


def estimate_cost(prompt_tokens, completion_tokens):
    # 费用 = 输入 token × 输入单价 + 输出 token × 输出单价（单价按每百万 token）
    return (prompt_tokens * PRICE_IN_PER_M + completion_tokens * PRICE_OUT_PER_M) / 1000000


def build_summary(records):
    # 汇总成功/失败/截断条数、token 合计、估算费用、平均耗时
    summary = {
        "count": 0,
        "ok": 0,
        "failed": 0,
        "truncated": 0,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_cost": 0.0,
        "total_elapsed": 0.0,
    }
    for rec in records:
        item = parse_record(rec)
        summary["count"] += 1
        if item["ok"]:
            summary["ok"] += 1
            if item["truncated"]:
                summary["truncated"] += 1
            summary["prompt_tokens"] += item["prompt_tokens"]
            summary["completion_tokens"] += item["completion_tokens"]
            summary["total_cost"] += estimate_cost(item["prompt_tokens"], item["completion_tokens"])
        else:
            summary["failed"] += 1
        summary["total_elapsed"] += item["elapsed"]
    if summary["count"] > 0:
        summary["success_rate"] = round(summary["ok"] / summary["count"] * 100, 1)
        summary["avg_elapsed"] = round(summary["total_elapsed"] / summary["count"], 2)
    else:
        summary["success_rate"] = 0.0
        summary["avg_elapsed"] = 0.0
    return summary


def print_list(records):
    # 逐条打印：序号 | 状态码 | 正常/截断/失败 | 耗时 | 问题 -> 回答
    if not records:
        print("没有日志记录")
        return
    for i, rec in enumerate(records, 1):
        item = parse_record(rec)
        if item["ok"]:
            flag = "截断" if item["truncated"] else "正常"
            answer = item["answer"] or "（空）"
            print(i, "|", item["status"], "|", flag, "|", item["elapsed"], "秒 |", item["question"], "->", answer)
        else:
            error = item["error"] or "未知错误"
            print(i, "|", item["status"], "| 失败 |", error, "|", item["question"])


def print_failures(records):
    # 只打印失败记录
    failures = []
    for rec in records:
        item = parse_record(rec)
        if not item["ok"]:
            failures.append(item)
    if not failures:
        print("没有失败记录")
        return
    print("失败记录：", len(failures), "条")
    for item in failures:
        print("  ", item["status"], "|", item["question"], "|", item["error"] or "未知错误")


def print_summary(summary):
    # 打印汇总报告
    print("=== LLM 调用摘要 ===")
    print("总条数：", summary["count"])
    print("成功：", summary["ok"], "｜失败：", summary["failed"], "｜截断：", summary["truncated"])
    print("成功率：", str(summary["success_rate"]) + "%")
    print("输入 token 合计：", summary["prompt_tokens"])
    print("输出 token 合计：", summary["completion_tokens"])
    print("平均耗时：", summary["avg_elapsed"], "秒")
    print("估算总费用：", round(summary["total_cost"], 6), "元")


def main():
    if len(sys.argv) < 2:
        print("用法：python day25_read.py <日志文件> [summary | list | failures]")
        return
    path = sys.argv[1]
    records = load_records(path)
    if not records:
        print("没有读到任何日志")
        return
    mode = sys.argv[2] if len(sys.argv) >= 3 else "summary"
    if mode == "list":
        print_list(records)
    elif mode == "failures":
        print_failures(records)
    else:
        print_summary(build_summary(records))


if __name__ == "__main__":
    main()
