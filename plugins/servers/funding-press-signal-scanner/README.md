# Mamba Labs Funding and Press Signal Scanner

Finds a company's funding rounds, executive moves, product launches, and acquisitions in public news and press sources, by company domain. Clay-ready output.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to one tool: the Mamba Labs Funding and Press Signal Scanner Actor (https://apify.com/mambalabs/funding-press-signal-scanner). Nothing runs on your computer.

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to check a company's recent funding and press signals.

## Data it sends

Sign in happens on apify.com through Apify's own OAuth; this plugin never asks for or handles an API key. Tool inputs (for example a company domain) go to Apify, which runs the Actor in your Apify account and returns the results. The Actor reads public news and press sources only and writes nothing to your other accounts. Runs bill to your Apify account at the Actor's listed price. Privacy policy: https://mambabuilt.com/privacy

## Links

- Actor: https://apify.com/mambalabs/funding-press-signal-scanner
- Apify MCP server docs: https://docs.apify.com/platform/integrations/mcp
- Support: https://mambabuilt.com/contact
- Privacy: https://mambabuilt.com/privacy
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/apify-route-funding-press-signal-scanner/plugins/servers/funding-press-signal-scanner

## License

MIT
