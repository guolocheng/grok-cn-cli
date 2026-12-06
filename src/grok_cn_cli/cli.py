"""grok-cn-cli: a Chinese-first command line chat client for xAI Grok."""
from __future__ import annotations

import argparse
import sys

from .client import DEFAULT_MODEL, GrokClient, GrokError

BANNER = """\
grok-cn-cli - Grok 中文命令行聊天工具
输入消息开始聊天；命令：/help 帮助  /reset 清空上下文  /model 查看模型  /exit 退出
"""

HELP = """\
可用命令：
  /help    显示这份帮助
  /reset   清空当前对话上下文
  /model   显示当前使用的模型
  /exit    退出程序
直接输入文字即可与 Grok 对话（支持多轮上下文）。
"""


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="grok-cn",
        description="Grok 中文命令行聊天工具 (Chinese CLI chat client for xAI Grok)",
    )
    p.add_argument("prompt", nargs="?", help="单次提问模式：直接给出问题，打印回答后退出")
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"模型名称（默认 {DEFAULT_MODEL}）")
    p.add_argument("--system", default=None, help="自定义系统提示词")
    p.add_argument("--demo", action="store_true", help="离线演示模式（不需要 API Key）")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    client = GrokClient(model=args.model)
    if args.system:
        client.system_prompt = args.system
    if args.demo:
        client.api_key = None

    if args.prompt:
        try:
            print(client.chat(args.prompt))
        except GrokError as e:
            print(f"错误：{e}", file=sys.stderr)
            return 1
        return 0

    print(BANNER)
    if not client.has_key and not args.demo:
        print("提示：未设置 XAI_API_KEY，已自动进入离线演示模式。\n")
    while True:
        try:
            text = input("你 > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见！")
            return 0
        if not text:
            continue
        if text in ("/exit", "/quit", "exit", "quit"):
            print("再见！")
            return 0
        if text == "/help":
            print(HELP)
            continue
        if text == "/reset":
            client.reset()
            print("上下文已清空。")
            continue
        if text == "/model":
            print(f"当前模型：{client.model}")
            continue
        try:
            reply = client.chat(text)
        except GrokError as e:
            print(f"错误：{e}", file=sys.stderr)
            continue
        print(f"Grok > {reply}\n")


if __name__ == "__main__":
    raise SystemExit(main())
