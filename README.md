# Mamba Labs Claude plugins

Claude plugin bundles for the hosted Mamba Labs MCP connectors at mcp.mambabuilt.com. Each bundle holds one remote MCP server and no local code.

- `plugins/categories/<category>/`: 8 category plugins. Each connects to https://mcp.mambabuilt.com/c/<category>/mcp, which holds every Mamba Labs tool in that category.
- `plugins/servers/<slug>/`: one plugin per Mamba Labs server. Each connects to https://mcp.mambabuilt.com/<slug>/mcp.

## Data it sends

Each tool runs a Mamba Labs Actor on Apify in your own Apify account. You sign in once through OAuth at mcp.mambabuilt.com by pasting your Apify API token (a free Apify account works). Tool inputs go to mcp.mambabuilt.com, which starts the run on Apify with your token and returns the results. Runs bill to your Apify account; the connectors are free.

Privacy: https://mambabuilt.com/privacy. Terms: https://mambabuilt.com/terms. Support: https://mambabuilt.com/contact.

## License

MIT
