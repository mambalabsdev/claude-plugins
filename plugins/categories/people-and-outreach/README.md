# Mamba Labs People and Outreach

Find and qualify the people at an account, find and verify their email or phone, score fit, and push leads to a sequencer.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 8 Mamba Labs Actors. Nothing runs on your computer.

- Company Role Email, Phone and Address Finder: https://apify.com/mambalabs/company-contact-details-extractor
- Contact Classifier: Department, Seniority, and Buying Role: https://apify.com/mambalabs/contact-classifier
- GTM Signals Aggregator: One Score, Signal Freshness: https://apify.com/mambalabs/b2b-buying-signals-hiring-tech-stack-intent-for-clay
- GTM Hiring Signal Scraper: Role Mix and Velocity: https://apify.com/mambalabs/gtm-hiring-signal-scraper
- Journalist and Media List Builder: Reporters by Recent Coverage: https://apify.com/mambalabs/journalist-media-list-builder
- Lead File Import Checker: https://apify.com/mambalabs/lead-file-import-checker
- Person LinkedIn URL Resolver, Stale Title Check: https://apify.com/mambalabs/person-linkedin-url-resolver
- Website Phrase and Business Model Classifier: https://apify.com/mambalabs/website-phrase-business-model-classifier

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the People and Outreach tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/people-and-outreach

## License

MIT
