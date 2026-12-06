import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from grok_cn_cli.client import GrokClient, Message, demo_reply


def test_demo_mode_replies_offline():
    client = GrokClient(api_key="")
    client.api_key = None
    reply = client.chat("你好")
    assert "离线演示" in reply
    assert len(client.history) == 2
    assert client.history[0] == Message("user", "你好")


def test_payload_includes_system_prompt_and_history():
    client = GrokClient(api_key="test-key")
    payload = client._payload([Message("user", "hi")])
    assert payload["messages"][0]["role"] == "system"
    assert "中文" in payload["messages"][0]["content"]
    assert payload["messages"][1] == {"role": "user", "content": "hi"}
    assert payload["model"]


def test_reset_clears_history():
    client = GrokClient(api_key=None)
    client.chat("一")
    client.reset()
    assert client.history == []


def test_demo_reply_echoes_input():
    assert "测试" in demo_reply("测试")
