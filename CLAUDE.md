# 持山 SEO Agent

## 项目简介
一个开源 SEO 智能系统，连接 Google Search Console，识别关键词缺口，分析竞争对手，并生成每周内容计划和 HTML 仪表盘。用户只需编辑 `config.yaml` 和 `brand-voice.md` 即可开始使用。

## 会话启动协议
每次会话开始时：
1. 读取 config.yaml 获取站点信息和参数配置
2. 阅读与当天任务相关的 skill 文件
3. 在执行任何内容任务前，先阅读 brand-voice.md
4. 检查 /reports/ 目录中的最新输出，再运行后续 skill

## 可用技能
- skills/gap-finder.md — 关键词发现、缺口区域分析、行动建议
- skills/competitor-intel.md — 竞争情报、威胁等级、竞品优势分析
- skills/brand-writer.md — 内容规划、品牌声音

## 关键命令
- "运行本周缺口分析" → 读取 skills/gap-finder.md，执行 scripts/gap_finder.py
- "运行竞争情报" → 读取 skills/competitor-intel.md，执行 scripts/competitor_intel.py
- "生成本周内容计划" → 读取 skills/brand-writer.md，执行 scripts/content_plan.py
- "构建仪表盘" → 使用本周报告执行 scripts/build_dashboard.py
- "运行完整周工作流" → 按顺序执行以下全部步骤：
  1. 运行缺口分析（scripts/gap_finder.py）
  2. 运行竞争情报（scripts/competitor_intel.py）
  3. 生成内容计划（scripts/content_plan.py）
  4. 构建仪表盘（scripts/build_dashboard.py）
  每步完成后以对话方式汇报发现，全部完成后给出总结

## 文件结构
config.yaml         — 站点配置（用户必须编辑此文件）
brand-voice.md      — 品牌声音档案（用户必须编辑此文件）
skills/             — skill 指令文件（Claude 在执行前先阅读这些文件）
scripts/            — Claude 执行的 Python 脚本，用于生成输出
scripts/utils/      — 共享工具层（配置加载、GSC 认证、搜索抽象）
reports/            — 每周输出，保存为 .md、.json 和 .html 文件
drafts/             — 文章草稿

## 配置说明
所有站点特定的参数都在 config.yaml 中配置，脚本通过 scripts/utils/config.py 读取。
API 凭证在 .env 中设置（参考 .env.example）。

## 输出格式规则
每个脚本保存两个文件：
1. 人类可读的 .md 报告 → /reports/
2. 机器可读的 .json 数据文件 → /reports/
仪表盘构建器读取 .json 文件来渲染 HTML 输出。

## 脚本运行注意
所有脚本需要在 scripts/ 目录下运行：
```
cd scripts && python gap_finder.py
cd scripts && python competitor_intel.py
cd scripts && python content_plan.py
cd scripts && python build_dashboard.py
```
