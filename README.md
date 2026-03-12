# 持山 SEO Agent

A Claude Code-powered SEO intelligence system that connects to Google Search Console, identifies keyword gaps, analyzes competitors, and generates weekly content plans with an HTML dashboard.

一个 Claude Code 驱动的 SEO 智能系统，连接 Google Search Console，识别关键词缺口，分析竞争对手，并生成每周内容计划和 HTML 仪表盘。

## Features / 功能

- **Keyword Gap Analysis** — Identifies keywords ranking in positions 5–20 with specific action recommendations
- **Competitive Intelligence** — Analyzes who's outranking you and why, with threat levels
- **Content Planning** — Generates weekly content plans with titles, intent classification, and briefs
- **HTML Dashboard** — Beautiful dark-theme dashboard summarizing all insights
- **Fully Configurable** — Edit `config.yaml` + `brand-voice.md` and you're ready to go

## Quick Start / 快速开始

### 1. Clone and install
```bash
git clone https://github.com/your-username/chishan-seo-agent.git
cd chishan-seo-agent
pip install -r requirements.txt
```

### 2. Configure your site
Edit `config.yaml` with your site info (see `config.example.yaml` for detailed comments):
```yaml
site:
  name: "Your Brand"
  url: "https://your-site.com"
  gsc_property: "sc-domain:your-site.com"
```

### 3. Set up Google OAuth
Follow [SETUP.md](SETUP.md) to configure Google Search Console API access.

### 4. Run with Claude Code
Open this project in Claude Code and say:
```
运行完整周工作流
```

## Architecture / 架构

```
config.yaml              ← 你只需编辑这个文件
brand-voice.md           ← 和这个文件
│
├── skills/              ← Claude 读取的指令文件
│   ├── gap-finder.md
│   ├── competitor-intel.md
│   └── brand-writer.md
│
├── scripts/             ← Python 分析脚本
│   ├── gap_finder.py
│   ├── competitor_intel.py
│   ├── content_plan.py
│   ├── build_dashboard.py
│   └── utils/           ← 共享工具层
│       ├── config.py    ← 配置加载器
│       ├── gsc_auth.py  ← GSC OAuth
│       └── search.py    ← 搜索抽象
│
└── reports/             ← 自动生成的输出
```

## Workflow / 工作流

The system runs as a sequential pipeline:

1. **Gap Analysis** → Connects to GSC, finds keyword opportunities
2. **Competitive Intel** → Searches competitors for each gap keyword
3. **Content Plan** → Scores and prioritizes, generates article briefs
4. **Dashboard** → Renders all data into an HTML dashboard

Each step saves `.md` (human-readable) + `.json` (machine-readable) to `/reports/`.

## Commands / 命令

| Command | Description |
|---|---|
| 运行本周缺口分析 | Run keyword gap analysis |
| 运行竞争情报 | Run competitive intelligence |
| 生成本周内容计划 | Generate weekly content plan |
| 构建仪表盘 | Build HTML dashboard |
| 运行完整周工作流 | Run all steps sequentially |

## Configuration / 配置

All site-specific parameters live in `config.yaml`:

- **site** — Brand name, URL, GSC property
- **dashboard** — Title, colors, footer text
- **audience** — Target audience, industry, content tone
- **seo** — Gap zone range, lookback days, keyword count
- **competitors** — High-authority domains, location/language codes

API credentials go in `.env` (see `.env.example`).

## License

MIT — see [LICENSE](LICENSE)
