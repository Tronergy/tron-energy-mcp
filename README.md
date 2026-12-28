# TRON energy MCP server: order energy in an AI chat

[中文](README.zh-CN.md) | [Русский](README.ru.md)

An MCP server for TRON energy. In a chat, your assistant reads the live price, creates an unpaid order and shows you what to pay. You pay from your own wallet. No account and no API key. Address:

```text
https://docs.tronergy.io/mcp
```

The server is run by [Tronergy](https://docs.tronergy.io/docs/guides/order-in-chat), a seller of TRON energy. It shows our prices, not a comparison of sellers. This repository holds the settings and a small test, not the code of the server.

Energy pays the network fee of a USDT (TRC-20) transfer. 65,000 energy covers one transfer to an address that already holds USDT, 131,000 one to an address that holds none. Without energy, the network burns about 6.4 or 13 TRX.

## Connect it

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

We ran these commands on 28 December 2026 with Claude Code 2.1.358 and Codex 0.180.0. Claude Code reported the server as connected. Codex saved it as enabled.

For Claude, ChatGPT, Cursor and VS Code, see the [MCP guide](https://docs.tronergy.io/docs/guides/mcp). In any other client that takes a remote server by address (Streamable HTTP), add the address above without a sign-in.

## Ask

```text
What does it cost to rent energy for one USDT transfer now?
```

```text
I want to send 25 USDT from ADDRESS_A to ADDRESS_B. Order the energy for it.
```

`ADDRESS_A` is your own wallet, which holds the USDT. It gets the energy.

1. The assistant creates an order and shows the exact amount, the address to pay and a payment page. An order that you do not pay costs nothing.
2. Compare both addresses and the address to pay with the payment page on dash.tronergy.io.
3. Pay the exact amount once, from your own wallet and not from an exchange.
4. Wait until the assistant says that the energy has arrived. Then send the USDT within 1 hour.

Keep up to 0.345 TRX for bandwidth, a separate fee. No tool asks for a private key or a seed phrase. Never give one to an assistant.

## Tools

| Tool | What it does |
| --- | --- |
| `get_energy_price` | Live price for an amount of energy, beside the TRX that the network would burn |
| `estimate_usdt_transfer` | Cost of one USDT transfer or of a payout with several |
| `get_price_history` | Our hourly prices of up to 7 days |
| `prepare_energy_order` | Price for one address and a link to the shop. Creates no order |
| `create_energy_order` | Creates an unpaid order |
| `get_energy_order` | Follows an order until the energy has arrived |
| `report_energy_payment` | Tells us which transaction paid an order. Moves no money |

For prices older than 7 days, see the open data in [tron-energy-price-history](https://github.com/Tronergy/tron-energy-price-history).

## Test

```sh
python3 -m unittest
```

The test asks the public server for its tools and for a price, and compares the tools with the table above. It needs Python 3.9 and no packages, and it creates no order.

`server.json` is a copy of our entry `io.tronergy/energy-price` in the [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.tronergy).

MIT licence.
