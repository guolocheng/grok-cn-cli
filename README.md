# grok-cn-cli 🦾

**Grok 中文命令行聊天工具** — a Chinese-first command line chat client for [xAI Grok](https://x.ai).

为中文用户写的 Grok 终端聊天工具：零第三方依赖（只用 Python 标准库），中文界面与中文系统提示词，支持多轮上下文。没有 API Key 也能用离线演示模式先体验完整交互。

A zero-dependency (stdlib-only) CLI chat client for the xAI Grok API, with a Chinese UI, a Chinese system prompt, multi-turn context, and an offline demo mode that works without an API key.

## 功能 Features

- 💬 交互式多轮聊天（自动维护上下文）
- ⚡ 单次提问模式：`grok-cn "帮我写一首关于青岛的短诗"`
- 🇨🇳 中文优先：界面、帮助、系统提示词均为中文，可用 `--system` 自定义
- 🔌 直连 xAI 官方 API（OpenAI 兼容接口 `https://api.x.ai/v1`）
- 🆓 离线演示模式：无 Key 也可运行、测试和演示
- 🪶 零依赖：Python 3.10+ 标准库即可运行

## 快速开始 Quick start

```bash
# 安装（在项目根目录）
pip install .

# 离线演示（不需要 API Key）
grok-cn --demo "你好"

# 真实调用 Grok：先设置 xAI API Key
export XAI_API_KEY="xai-你的密钥"
grok-cn "用一句话介绍青岛"
grok-cn            # 进入交互模式
```

也可以不安装直接运行：

```bash
PYTHONPATH=src python -m grok_cn_cli --demo "你好"
```

## 交互命令 In-chat commands

| 命令 | 作用 |
| --- | --- |
| `/help` | 显示帮助 |
| `/reset` | 清空当前对话上下文 |
| `/model` | 显示当前模型 |
| `/exit` | 退出 |

## 配置 Configuration

| 环境变量 / 参数 | 说明 | 默认值 |
| --- | --- | --- |
| `XAI_API_KEY` | xAI API 密钥（在 console.x.ai 申请） | 无（自动进入演示模式） |
| `--model` | 模型名称 | `grok-4` |
| `--system` | 自定义系统提示词 | 内置中文提示词 |

## 开发 Development

```bash
PYTHONPATH=src python -m pytest tests/ -q
```

## 路线图 Roadmap

- [ ] 流式输出（streaming）
- [ ] 图片理解（传入图片文件提问）
- [ ] 对话保存/导出为 Markdown
- [ ] Grok Live Search 实时搜索开关

## License

MIT — 见 [LICENSE](LICENSE)。

---

Built with the xAI Grok API. This is an independent open-source project, not affiliated with xAI.
申请 Grok for Builders 时如实说明：本项目为新建开源项目，正在使用 Grok API 进行开发。
