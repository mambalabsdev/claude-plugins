# Mamba Labs Products and Markets

Research a market and the companies in it: find the stores that sell a product and the platform each runs on, find manufacturers and suppliers, and read SEC filings, insider trades, private funding, and reporting dates.

Most tools read company websites, government registries (SEC EDGAR and EU public contract awards), or open data (Wikidata), or combine several sources. Four tools read one platform's public pages: Yahoo Finance, Google Play, the Shopify App Store and Chrome Web Store, and Amazon reviews.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 17 Mamba Labs Actors. Nothing runs on your computer.

- Amazon Top Reviews with Topic Tags, 8 Marketplaces: https://apify.com/mambalabs/amazon-top-reviews-scraper
- Ecommerce Platform Profiler: Payments, Apps, Catalog Signals: https://apify.com/mambalabs/ecommerce-platform-profiler
- Ecommerce Store Discovery with Theme and Review App: https://apify.com/mambalabs/ecommerce-store-discovery
- European Suppliers by Product: EU Contract Winners: https://apify.com/mambalabs/europages-suppliers
- Google Play App Details with Change Tracking: https://apify.com/mambalabs/google-play-app-details
- Integration and Marketplace Presence Mapper, with Rollup: https://apify.com/mambalabs/integration-marketplace-presence-mapper
- Lookalike Companies from Seed Domains, With Match Reasons: https://apify.com/mambalabs/lookalike-company-finder
- Manufacturer and Supplier Finder: https://apify.com/mambalabs/manufacturer-supplier-finder
- Private Company Funding History: SEC Form D and Form C: https://apify.com/mambalabs/private-company-funding-history
- Reporting Window Finder with Outreach Action: https://apify.com/mambalabs/public-company-reporting-window-finder
- SEC EDGAR Filings Search with 8-K Item Labels: https://apify.com/mambalabs/sec-edgar-filings-search
- SEC Form 4 Insider Trades with Percent of Holdings Traded: https://apify.com/mambalabs/sec-form4-insider-trades
- Shopify App Store and Chrome Web Store Listings with Pricing: https://apify.com/mambalabs/shopify-app-store-chrome-web-store-listings
- Streaming Subscription Prices by Country, in Local and USD: https://apify.com/mambalabs/streaming-subscription-prices-by-country
- Website Phrase and Business Model Classifier: https://apify.com/mambalabs/website-phrase-business-model-classifier
- Wikidata Company Facts: https://apify.com/mambalabs/wikidata-company-facts
- Yahoo Finance Quotes and Fundamentals with 52 Week Position: https://apify.com/mambalabs/yahoo-finance-quotes-fundamentals

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Products and Markets tools.

## Data it sends

Sign in happens on apify.com through Apify's own OAuth; this plugin never asks for or handles an API key. Tool inputs (for example a company domain or a search term) go to Apify, which runs the Actor in your Apify account and returns the results. The Actors read public data only and write nothing to your other accounts. Runs bill to your Apify account at each Actor's listed price. Privacy policy: https://mambabuilt.com/privacy

## Data sources, legal basis, and opt-out

- **Sources.** Each Actor reads pages and public endpoints that the site or platform serves to any visitor without signing in, such as company websites, public profiles, public listings, and public registries. No Actor uses a login, a private API, or data bought from a broker.
- **Legal basis.** Where a result names a person, it is business information that the person or their employer published for others to see. Mamba Mindset Growth B.V. relies on legitimate interest under GDPR Article 6(1)(f) to process it, and processes no more than the published fields.
- **Opt-out.** A listed person can ask to be removed by emailing labs@mambamindsetgrowth.com or by opening an issue on the Actor's Issues tab on Apify, naming the page and the person. The record is removed from our cache and added to a suppression list within 30 days. We cannot remove it from the original site, where it is published.

## Links

- Mamba Labs on Apify: https://apify.com/mambalabs
- Apify MCP server docs: https://docs.apify.com/platform/integrations/mcp
- Support: https://mambabuilt.com/contact
- Privacy: https://mambabuilt.com/privacy
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/products-and-markets

## License

MIT
