# Mamba Labs Wcag Accessibility Audit

MCP server for WCAG Accessibility Audit. Audit any website with axe-core in a real browser and get one row per domain: WCAG 2.0, 2.1, and 2.2 issues found by automated checks by severity, top failing rules, sample elements, a score, European Accessibility Hosted MCP connector; runs bill to your own Apify account.

## What it does

This plugin connects Claude to the hosted Mamba Labs MCP connector at https://mcp.mambabuilt.com/wcag-accessibility-audit/mcp. Nothing runs on your computer.

## Setup

1. Install the plugin.
2. When Claude connects, sign in at mcp.mambabuilt.com and paste your Apify API token (https://console.apify.com/account/integrations). A free Apify account works.
3. Ask Claude to use the tools.

## Data it sends

Data handling: each tool runs a Mamba Labs Actor on Apify in your own Apify account. You sign in once through OAuth at mcp.mambabuilt.com by pasting your Apify API token (a free Apify account works). The connector sends your tool inputs (for example a company domain or a search term) to mcp.mambabuilt.com, which starts the run on Apify with your token and returns the results. It reads public web data only and writes nothing to your other accounts. Runs bill to your Apify account at each Actor's listed price; the connector itself is free. Privacy policy: https://mambabuilt.com/privacy

## Links

- Docs: https://mambabuilt.com/servers/wcag-accessibility-audit
- Support: https://mambabuilt.com/contact
- Privacy: https://mambabuilt.com/privacy
- Terms: https://mambabuilt.com/terms
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/servers/wcag-accessibility-audit

## License

MIT
