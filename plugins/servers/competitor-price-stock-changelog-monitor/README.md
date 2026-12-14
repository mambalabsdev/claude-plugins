# Mamba Labs Competitor Price Stock Changelog Monitor

MCP server for Competitor Price, Stock, and Changelog Monitor. Watch competitor stores and SaaS sites and get only what changed since the last run: price, sale price, and stock per variant, new and removed products, plan prices, and changelog entries. Run Hosted MCP connector; runs bill to your own Apify account.

## What it does

This plugin connects Claude to the hosted Mamba Labs MCP connector at https://mcp.mambabuilt.com/competitor-price-stock-changelog-monitor/mcp. Nothing runs on your computer.

## Setup

1. Install the plugin.
2. When Claude connects, sign in at mcp.mambabuilt.com and paste your Apify API token (https://console.apify.com/account/integrations). A free Apify account works.
3. Ask Claude to use the tools.

## Data it sends

Data handling: each tool runs a Mamba Labs Actor on Apify in your own Apify account. You sign in once through OAuth at mcp.mambabuilt.com by pasting your Apify API token (a free Apify account works). The connector sends your tool inputs (for example a company domain or a search term) to mcp.mambabuilt.com, which starts the run on Apify with your token and returns the results. It reads public web data only and writes nothing to your other accounts. Runs bill to your Apify account at each Actor's listed price; the connector itself is free. Privacy policy: https://mambabuilt.com/privacy

## Links

- Docs: https://mambabuilt.com/servers/competitor-price-stock-changelog-monitor
- Support: https://mambabuilt.com/contact
- Privacy: https://mambabuilt.com/privacy
- Terms: https://mambabuilt.com/terms
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/servers/competitor-price-stock-changelog-monitor

## License

MIT
