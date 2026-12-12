# Paper-Agent 🎓 你的赛博导师 · 每日论文情报

> 每天从 arXiv 抓取与你研究方向相关的新论文，由大模型扮演一位**严格、毒舌的博士导师**逐篇点评，并结合*你自己的课题背景*告诉你：这篇值不值得读、能给你的研究带来什么。结果以日报形式推送到微信。
>
> *An LLM "PhD supervisor" that reads new arXiv papers in your field every day, critiques them against **your own** research context, and pushes a digest to WeChat.*

## 它和普通的论文订阅有什么不同

| 普通 arXiv 订阅 | Paper-Agent |
|---|---|
| 按关键词推一堆标题和摘要 | 每篇给出**一句话核心贡献** |
| 需要自己判断质量 | **优缺点点评**：baseline 弱不弱？是不是 A+B 拼凑？ |
| 和你的课题无关的也照推 | 基于你的研究背景判断**相关性**，相关的给出一个可动手的实验建议，无关的直接说 Skip |

## 日报长什么样

```
🎓 Demo 的科研日报
────────────────────────────
📄 <论文标题（可点击跳转 arXiv）>
   作者 · 日期

   核心一句话：提出了一种……的新损失函数
   毒舌点评：
     + 在真实机器人上做了闭环实验
     − baseline 只比了 2021 年的方法，本质是 A+B
   对我的价值：可以借鉴其延迟补偿模块，建议在你的遥操作平台上做一次……
```

## 工作流程

```
arXiv 检索（关键词 × 学科分类，最近 N 天）
        │
        ▼
LLM 逐篇点评（导师人设 + 你的研究背景）
        │
        ▼
汇总成 HTML 日报 ──► PushPlus 推送到微信
```

## 快速开始

```bash
git clone https://github.com/<your-name>/<repo>.git
cd <repo>
pip install -r requirements.txt

cp .env.example .env                       # 填入 LLM API Key 和 PushPlus token
cp data/users.example.json data/users.json # 填入你的关键词和研究背景

python main.py
```

- **LLM**：默认使用 [SiliconFlow](https://siliconflow.cn) 上的 DeepSeek-V3；任何 OpenAI 兼容接口都可以，改 `LLM_BASE_URL` 和 `LLM_MODEL` 即可。
- **推送**：使用 [PushPlus](https://www.pushplus.plus) 推送到微信，在官网获取 token。

## 配置订阅者 `data/users.json`

可以配置多个人，每人一份独立的日报：

| 字段 | 说明 |
|---|---|
| `name` | 日报标题里显示的名字 |
| `is_active` | 设为 `false` 可暂停该订阅者 |
| `research_keywords` | arXiv 检索关键词（OR 关系） |
| `arxiv_categories` | 可选，限定学科分类，默认 `cs.RO / cs.CV / cs.AI / eess.SP` |
| `context_prompt` | **最关键**：用几句话描述你的课题和关注点，导师会据此判断相关性 |
| `push_token` | 推送 token；建议填**环境变量名**（如 `PUSHPLUS_TOKEN`），不要把 token 本身写进文件 |
| `language` | `zh` 或 `en` |

`.env` 和 `data/users.json` 已在 `.gitignore` 中，不会被提交。

## 用 GitHub Actions 自动运行

1. Fork 本仓库。
2. 在 **Settings → Secrets and variables → Actions** 里添加：
   - `LLM_API_KEY`
   - `PUSHPLUS_TOKEN`
   - `USERS_DB_SECRET`：把 `users.json` 的完整内容粘贴进去
3. 在 **Actions** 页面点 **Run workflow** 手动运行一次，检查效果。
4. **每日定时推送默认关闭。** 需要的话，把 [`.github/workflows/daily_run.yml`](.github/workflows/daily_run.yml) 里 `schedule` 那几行的注释去掉（默认是北京时间每天 8:00）。

## 项目结构

```
├── main.py                     # 入口：遍历订阅者 → 抓取 → 点评 → 推送
├── config/settings.py          # API 配置、订阅者加载
├── core/fetcher.py             # arXiv 检索
├── core/analyzer.py            # 调用 LLM 点评
├── core/notifier.py            # PushPlus 推送
├── templates/supervisor_prompt.py  # 导师人设 prompt
└── data/users.example.json     # 订阅者配置示例
```

## 自定义

- **导师风格**：修改 [`templates/supervisor_prompt.py`](templates/supervisor_prompt.py)。
- **推送渠道**：在 [`core/notifier.py`](core/notifier.py) 中替换为邮件、飞书、Slack 等。

## License

[MIT](LICENSE)
