# Mamba Labs Products and Markets

Product listings, prices, stock, reviews, app store data, travel fares, and market data.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 8 Mamba Labs Actors. Nothing runs on your computer.

- Amazon Top Reviews with Topic Tags, 8 Marketplaces: https://apify.com/mambalabs/amazon-top-reviews-scraper
- Google Play App Details with Change Tracking: https://apify.com/mambalabs/google-play-app-details
- Shopify App Store and Chrome Web Store Listings with Pricing: https://apify.com/mambalabs/shopify-app-store-chrome-web-store-listings
- Streaming Subscription Prices by Country, in Local and USD: https://apify.com/mambalabs/streaming-subscription-prices-by-country
- TCGplayer Card Prices: https://apify.com/mambalabs/tcgplayer-card-prices
- TikTok Shop Products: https://apify.com/mambalabs/tiktok-shop-products
- Yahoo Finance Quotes and Fundamentals with 52 Week Position: https://apify.com/mambalabs/yahoo-finance-quotes-fundamentals
- Zillow Listing Details, Price Cuts and Days on Market: https://apify.com/mambalabs/zillow-listing-details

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
