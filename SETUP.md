# 安装指南

## 第 1 步 — 安装依赖
```bash
pip install -r requirements.txt
```

## 第 2 步 — 配置你的站点
```bash
# 编辑 config.yaml，填入你的站点信息
# 参考 config.example.yaml 了解每个字段的含义
```

必须填写的字段：
- `site.name` — 你的品牌名
- `site.url` — 你的网站 URL
- `site.gsc_property` — Google Search Console 资源格式

## 第 3 步 — 填写品牌声音
编辑 `brand-voice.md`，按照模板中的 `[占位符]` 提示填入你的品牌信息。这会让内容计划更贴合你的风格。

## 第 4 步 — Google Search Console OAuth 授权（约 10 分钟）

1. 前往 https://console.cloud.google.com/
2. 创建新项目（或选择已有项目）
3. 进入 **APIs & Services → Library**
4. 搜索 "Google Search Console API" → 启用
5. 进入 **APIs & Services → Credentials**
6. 点击 **Create Credentials → OAuth client ID**
7. 应用类型选择：**Desktop app**
8. 下载 JSON 文件 → 重命名为 `credentials.json`
9. 将 `credentials.json` 放在项目根目录
10. 进入 **APIs & Services → OAuth consent screen**
11. 添加你的 Google 账号为测试用户（如果是外部应用类型）

## 第 5 步 — 设置 .env 文件
```bash
cp .env.example .env
```
`.env` 文件中的 `GSC_CLIENT_SECRET_FILE` 默认值 `credentials.json` 通常无需修改。

## 第 6 步 — 首次运行（会触发 OAuth 浏览器登录）
```bash
cd scripts && python gap_finder.py
```
浏览器窗口会弹出，要求你使用 Google 账号授权。
授权完成后会保存 `token.pickle` 文件 — 之后无需再次授权。

## 第 7 步 — 让 Claude Code 运行工作流
在此项目目录中打开 Claude Code，输入：
```
运行本周缺口分析
```
Claude 会读取 skills/gap-finder.md，运行脚本，并向你汇报发现。

## 第 8 步 — 运行完整周工作流
```
运行完整周工作流
```
Claude 会按顺序运行所有脚本，最后构建仪表盘。

## 验证配置
运行以下命令检查 config.yaml 是否完整：
```bash
python scripts/utils/config.py
```

## 可选 — DataForSEO 设置
在 https://dataforseo.com 注册（按量付费，典型用量约 $50/月）
将你的登录名和密码添加到 `.env`：
```
DATAFORSEO_LOGIN=your@email.com
DATAFORSEO_PASSWORD=yourpassword
```
这将解锁真实搜索量数据和竞争对手分析。
即使没有 DataForSEO，系统也会使用 GSC 展示量数据作为搜索量近似值 — 仍然有用。

## 常见问题

### OAuth 授权失败
- 确认 credentials.json 在项目根目录
- 确认 Google Cloud 项目已启用 Search Console API
- 确认你的 Google 账号已添加为 OAuth 测试用户

### GSC 无数据返回
- 确认 config.yaml 中 `site.gsc_property` 格式正确
- 域名资源：`sc-domain:yourdomain.com`
- URL 前缀资源：`https://www.yourdomain.com/`
- 确认你的 Google 账号有该站点的 GSC 权限

### token.pickle 过期
删除 `token.pickle` 文件，重新运行脚本即可触发新的授权流程。
