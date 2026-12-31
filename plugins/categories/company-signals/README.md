# Mamba Labs Company Signals

Buying signals about target accounts: hiring, funding, tech stack, ads, news, launches, and change events read from public sources.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 16 Mamba Labs Actors. Nothing runs on your computer.

- AI Tooling Detector: https://apify.com/mambalabs/ai-tooling-detector
- Company Change Event Feed with Top Change Digest: https://apify.com/mambalabs/company-change-event-feed
- Event Presence Index: Conferences a Company Attends: https://apify.com/mambalabs/event-presence-index
- Funding and Press Signal Scanner: Track New Events: https://apify.com/mambalabs/funding-press-signal-scanner
- Google Trends Scraper with Seasonality and Breakouts: https://apify.com/mambalabs/google-trends-scraper
- GTM Hiring Signal Scraper: Role Mix and Velocity: https://apify.com/mambalabs/gtm-hiring-signal-scraper
- Integration and Marketplace Presence Mapper, with Rollup: https://apify.com/mambalabs/integration-marketplace-presence-mapper
- Job Board Keyword Signal Scanner: https://apify.com/mambalabs/job-board-keyword-signal-scanner
- LinkedIn Post Tracker with Topic Tags and Posting Cadence: https://apify.com/mambalabs/linkedin-post-engager-capture
- News Site Article Archive by Date Range, Years Back: https://apify.com/mambalabs/news-site-article-archive
- Newsletter Sponsor Tracker: https://apify.com/mambalabs/newsletter-sponsor-tracker
- Private Company Funding History: SEC Form D and Form C: https://apify.com/mambalabs/private-company-funding-history
- US and UK Contract Award Winners with Every Awarding Body: https://apify.com/mambalabs/public-award-monitor
- Reporting Window Finder with Outreach Action: https://apify.com/mambalabs/public-company-reporting-window-finder
- Publishing Frequency Tracker: Blog Cadence and Trend: https://apify.com/mambalabs/blog-publishing-frequency
- Workplace Program Detector: ERG, DEI, Wellbeing, Leave: https://apify.com/mambalabs/workplace-program-detector

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Company Signals tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/company-signals

## License

MIT
