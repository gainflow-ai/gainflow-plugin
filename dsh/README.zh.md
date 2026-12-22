# Gainflow for DeepSeek Harness

[English](README.md) | 中文

为 [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) 提供实时网页数据。一个插件即可接入 [Gainflow](https://gainflow.ai) MCP 服务器，并附带相应技能，告诉 Agent 何时使用它。

- **读取网页：** 将任意公开网页或 PDF 的当前内容转换为干净的 Markdown 或 JSON。
- **监控网页：** 用自然语言描述要关注的变化，通过邮件、Slack、Telegram 或 webhook 接收提醒。
- **查询品牌：** 获取公司的 logo、配色和字体，或可供 Agent 直接使用的 DESIGN.md。
- **搜索、站点地图和爬取：** 还没有网址时使用。

## 安装

```bash
dsh plugin --profile web add dsh-plugin-gainflow
```

启动 `dsh web`，打开 **插件 → Gainflow**，点击 **连接 Gainflow** 登录。新账号每月有 1,000 免费额度。

没有浏览器的环境，请在启动 DSH 前将 `GAINFLOW_API_KEY` 设为 [app.gainflow.ai/api-keys](https://app.gainflow.ai/api-keys) 中的密钥。插件只会把它发送给 `mcp.gainflow.ai`。

如果 profile 中已有名为 `gainflow` 的 MCP 服务器，插件会保留原有配置，只添加技能。

需要 DSH 0.3.0-rc.1 或更高版本，以及包含 MCP 管理器的 profile，例如 `web`。工具按需加载，Agent 用到之前不会占用提示词。

## 技能

`brand-kit`、`company-brief`、`gainflow`（REST API 与 SDK）、`kyb-review`、`merchant-codes`、`price-comparison`、`watch-page`。

读取网页、查询品牌和运行监控会消耗额度，详见 [Credits](https://docs.gainflow.ai/credits)。

## 许可证

MIT
