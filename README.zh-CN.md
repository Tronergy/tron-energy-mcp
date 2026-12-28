# TRON 能量 MCP 服务器：在 AI 聊天中订购能量

[English](README.md) | [Русский](README.ru.md)

在 AI 聊天中订购 TRON（波场）能量的 MCP 服务器：查实时价格，创建未付款订单，再由你用自己的钱包付款。无需账户，也不需要 API 密钥。地址：

```text
https://docs.tronergy.io/mcp
```

服务器由 TRON 能量卖家 [Tronergy](https://docs.tronergy.io/zh/docs/guides/order-in-chat) 运行，显示的是我们自己的价格，不是各卖家的比较。本仓库只有设置方法和一个小测试，不包含服务器代码。

能量用来支付 USDT（TRC-20）转账的网络手续费。接收地址已有 USDT 时，一笔转账用 65,000 能量；没有 USDT 时用 131,000 能量。没有能量时，网络会燃烧约 6.4 或 13 TRX。

## 连接

**Claude Code**

```sh
claude mcp add --transport http tronergy https://docs.tronergy.io/mcp
claude mcp list
```

**Codex**

```sh
codex mcp add tronergy --url https://docs.tronergy.io/mcp
codex mcp list
```

2026 年 12 月 28 日，我们用 Claude Code 2.1.358 和 Codex 0.180.0 运行过这些命令。Claude Code 显示服务器已连接，Codex 将它保存为已启用。

Claude、ChatGPT、Cursor 和 VS Code 的设置见 [MCP 指南](https://docs.tronergy.io/zh/docs/guides/mcp)。其他客户端如果支持按地址添加远程服务器（Streamable HTTP），填写上面的地址即可，不用登录。

## 提问

```text
现在租能量转一笔 USDT 要多少钱？
```

```text
我要从 ADDRESS_A 向 ADDRESS_B 转 25 USDT，请帮我订购所需的能量。
```

`ADDRESS_A` 是你自己的、持有 USDT 的钱包，能量会到这个地址。

1. 助手创建订单，并显示准确金额、收款地址和付款页面。不付款就不产生费用。
2. 核对两个地址，并将收款地址与 dash.tronergy.io 付款页面上的地址比较。
3. 用自己的钱包一次付清准确金额，不要从交易所付款。
4. 等助手告诉你能量已到账，再在 1 小时内转出 USDT。

带宽费用另计，请预留最多 0.345 TRX。没有任何工具会索要私钥或助记词，也不要把它们告诉任何助手。

## 工具

| 工具 | 作用 |
| --- | --- |
| `get_energy_price` | 查询一定数量能量的实时价格，并列出网络会燃烧的 TRX |
| `estimate_usdt_transfer` | 估算一笔或多笔 USDT 转账的费用 |
| `get_price_history` | 查询我们最多 7 天的每小时价格 |
| `prepare_energy_order` | 查询某个地址的价格并给出商店链接，不创建订单 |
| `create_energy_order` | 创建未付款的订单 |
| `get_energy_order` | 跟踪订单，直到能量到账 |
| `report_energy_payment` | 告诉我们哪笔交易支付了订单，不会转移资金 |

## 测试

```sh
python3 -m unittest
```

测试会向公共服务器查询工具列表和价格，并与上表比较。需要 Python 3.9，无需安装其他包，也不会创建订单。

`server.json` 是我们在 [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.tronergy) 中的条目 `io.tronergy/energy-price` 的副本。

MIT 许可证。
