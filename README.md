# us-federal-register-cli

Zero-dependency Python 3 CLI for the official **US Federal Register API** (`federalregister.gov`) — track live **Executive Orders, Tariffs, Final Rules, Proposed Rules, and SEC / FDA / EPA Regulatory Notices** in JSON, CSV, or table format with **zero API keys** and **zero third-party packages**.

Built for regulatory compliance teams, quant/finance analysts, legal-tech builders, and AI/MCP agent pipelines.

---

## Quick Start

Requires Python 3.8+ (standard library only — no `pip install` needed).

```bash
git clone https://github.com/toanbt09091997/us-federal-register-cli.git
cd us-federal-register-cli

# 1. Latest tariff & trade regulatory updates
python fedreg_cli.py --query tariff --limit 5 --format table

# 2. Latest Presidential Executive Orders (JSON)
python fedreg_cli.py --type presdoc --limit 5 --format json

# 3. Latest SEC final/proposed rules exported to CSV
python fedreg_cli.py --agency securities-and-exchange-commission --limit 20 --format csv --out sec_rules.csv
```

---

## Automate Regulatory, Financial & B2B Alerts (n8n + Apify MCP)

Need scheduled Slack/Webhook compliance monitors or cloud MCP Actors ready for Claude Desktop & Cursor?

- 📦 **[n8n Finance & Compliance Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — **10 zero-API-key n8n workflows** covering **US Federal Register**, **SEC EDGAR**, **US FDA Recalls & 510(k)**, **EU TED Tenders**, **ClinicalTrials.gov**, **OSV.dev CVEs**, **Hacker News**, **HuggingFace**, and **GitHub AI**.
- ⚡ **[B2B AI & n8n Automation Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 production n8n workflows + Claude/Cursor MCP configs + Python runner.
- 🔍 **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — Manifest V3 Chrome extension for 1-click website tech stack, contacts & lead export.
- ☁️ **[SEC EDGAR Filings & Insider Monitor (Apify Cloud MCP Actor)](https://apify.com/toanbd_dev/sec-edgar-filings-insider-monitor)** — Managed cloud filings & XBRL extractor ready for Claude, Cursor & n8n.
- 🌐 **[Full Product Hub & Open-Source Catalog](https://toanbt09091997.github.io/)**

---

## License
MIT License — free for personal, research, and commercial use.
