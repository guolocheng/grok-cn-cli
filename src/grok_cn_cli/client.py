"""Minimal xAI Grok API client using only the Python standard library.

The xAI API is OpenAI-compatible: POST https://api.x.ai/v1/chat/completions
with a Bearer token in the XAI_API_KEY environment variable.
"""
from __future__ import annotations

import json
import os
import urllib.request
import urllib.error
from dataclasses import dataclass, field

API_BASE = "https://api.x.ai/v1"
DEFAULT_MODEL = "grok-4"


class GrokError(RuntimeError):
    pass


@dataclass
class Message:
    role: str
    content: str

    def to_dict(self) -> dict:
        return {"role": self.role, "content": self.content}


@dataclass
class GrokClient:
    api_key: str | None = None
    model: str = DEFAULT_MODEL
    base_url: str = API_BASE
    system_prompt: str = "你是一个乐于助人的中文 AI 助手，回答简洁、准确。"
    history: list[Message] = field(default_factory=list)

    def __post_init__(self):
        if self.api_key is None:
            self.api_key = os.environ.get("XAI_API_KEY")

    @property
    def has_key(self) -> bool:
        return bool(self.api_key)

    def _payload(self, messages: list[Message], stream: bool = False) -> dict:
        msgs = [{"role": "system", "content": self.system_prompt}]
        msgs += [m.to_dict() for m in messages]
        return {"model": self.model, "messages": msgs, "stream": stream}

    def chat(self, user_text: str) -> str:
        """Send one turn and return the assistant reply (non-streaming)."""
        self.history.append(Message("user", user_text))
        if not self.has_key:
            reply = demo_reply(user_text)
            self.history.append(Message("assistant", reply))
            return reply
        body = json.dumps(self._payload(self.history)).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=body,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:500]
            raise GrokError(f"xAI API error {e.code}: {detail}") from e
        except urllib.error.URLError as e:
            raise GrokError(f"Network request failed: {e.reason}") from e
        reply = data["choices"][0]["message"]["content"]
        self.history.append(Message("assistant", reply))
        return reply

    def reset(self) -> None:
        self.history.clear()


def demo_reply(user_text: str) -> str:
    """Offline demo reply used when no API key is configured."""
    return (
        "【离线演示模式】未检测到 XAI_API_KEY，所以这是一条本地演示回复。\n"
        f"你刚才说的是：「{user_text}」\n"
        "设置环境变量 XAI_API_KEY 后，我就会通过 xAI 官方 API 调用 Grok 模型真实回答。"
    )
