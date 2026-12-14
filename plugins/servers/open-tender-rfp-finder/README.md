# Mamba Labs Open Tender Rfp Finder

MCP server for Open Tender and RFP Finder. Find open public tenders and RFPs by keyword, CPV code, and country from UK Contracts Finder, UK Find a Tender, EU TED, and CanadaBuys: one row per notice with buyer, deadline, value, codes, and link. Runs on Api Hosted MCP connector; runs bill to your own Apify account.

## What it does

This plugin connects Claude to the hosted Mamba Labs MCP connector at https://mcp.mambabuilt.com/open-tender-rfp-finder/mcp. Nothing runs on your computer.

## Setup

1. Install the plugin.
2. When Claude connects, sign in at mcp.mambabuilt.com and paste your Apify API token (https://console.apify.com/account/integrations). A free Apify account works.
3. Ask Claude to use the tools.

## Data it sends

Data handling: each tool runs a Mamba Labs Actor on Apify in your own Apify account. You sign in once through OAuth at mcp.mambabuilt.com by pasting your Apify API token (a free Apify account works). The connector sends your tool inputs (for example a company domain or a search term) to mcp.mambabuilt.com, which starts the run on Apify with your token and returns the results. It reads public web data only and writes nothing to your other accounts. Runs bill to your Apify account at each Actor's listed price; the connector itself is free. Privacy policy: https://mambabuilt.com/privacy

## Links

- Docs: https://mambabuilt.com/servers/open-tender-rfp-finder
- Support: https://mambabuilt.com/contact
- Privacy: https://mambabuilt.com/privacy
- Terms: https://mambabuilt.com/terms
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/servers/open-tender-rfp-finder

## License

MIT
