# Mamba Labs Lead Lists

Build lists of companies and businesses from maps, directories, portfolios, marketplaces, and registries.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 16 Mamba Labs Actors. Nothing runs on your computer.

- BBB Business Search with Quote Requests and Distance: https://apify.com/mambalabs/bbb-business-search
- Company Discovery List Builder: Hiring Tier and Job Share: https://apify.com/mambalabs/company-discovery-list-builder
- Contractor License Search with Expiry Flag, CA, TX, WA, OR, LA: https://apify.com/mambalabs/contractor-license-lookup
- Ecommerce Store Discovery with Theme and Review App: https://apify.com/mambalabs/ecommerce-store-discovery
- European Suppliers by Product: EU Contract Winners: https://apify.com/mambalabs/europages-suppliers
- Eventbrite Events Scraper with Days to Event and Weekend Flag: https://apify.com/mambalabs/eventbrite-events-scraper
- Expert Witness Finder, US and Australia, Ranked by Contact: https://apify.com/mambalabs/expert-witness-directory
- Google Maps Places Scraper with Website Check: https://apify.com/mambalabs/google-maps-places-scraper
- Houzz Professionals Directory with Website Email Check: https://apify.com/mambalabs/houzz-professionals
- HubSpot and Salesforce Partner Directory with Website Check: https://apify.com/mambalabs/hubspot-salesforce-partner-directory
- Local Business Lead Builder with Chain and Franchise Flag: https://apify.com/mambalabs/local-business-lead-builder
- Lookalike Companies from Seed Domains, With Match Reasons: https://apify.com/mambalabs/lookalike-company-finder
- Luma Events Scraper with Host Company Domains: https://apify.com/mambalabs/luma-events-scraper
- Manufacturer and Supplier Finder: https://apify.com/mambalabs/manufacturer-supplier-finder
- Partner and Member Directory Extractor, New Listings Tracked: https://apify.com/mambalabs/partner-member-directory-extractor
- US Building Permits with Trade Tags: https://apify.com/mambalabs/us-building-permits

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Lead Lists tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/lead-lists

## License

MIT
