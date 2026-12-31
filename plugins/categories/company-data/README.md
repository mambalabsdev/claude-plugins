# Mamba Labs Company Data

Turn a company name or domain into firmographics, identity, registry records, filings, social presence, and domain facts.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 28 Mamba Labs Actors. Nothing runs on your computer.

- Agent Accessibility Auditor, With the Top Fix per Site: https://apify.com/mambalabs/agent-accessibility-auditor
- Agent to Brokerage Resolver: License Register Lookup: https://apify.com/mambalabs/agent-brokerage-resolver
- Bluesky Brand Presence Mapper with Posting Activity: https://apify.com/mambalabs/bluesky-brand-presence-mapper
- Brazil CNPJ Company Data with Sector and Company Age: https://apify.com/mambalabs/brazil-cnpj-company-data
- Clinical Trials Sponsor Pipeline with Readout Windows: https://apify.com/mambalabs/clinical-trials-sponsor-pipeline
- Company Social Presence Mapper, With Total Audience: https://apify.com/mambalabs/company-social-presence-mapper
- Domain to LinkedIn URL Resolver, Verified with Change Tracking: https://apify.com/mambalabs/domain-to-linkedin-url-resolver
- Ecommerce Platform Profiler: Payments, Apps, Catalog Signals: https://apify.com/mambalabs/ecommerce-platform-profiler
- Form 5500 Employee Benefit Plans and Broker Commissions: https://apify.com/mambalabs/form-5500-benefit-plans
- NPI Registry Enricher with OIG Exclusion Check: https://apify.com/mambalabs/healthcare-provider-npi-enricher
- India MCA Company Data: LLP Partners, DIN Directors, CIN Decode: https://apify.com/mambalabs/india-mca-company-data
- LinkedIn Company Page Details with Website Check: https://apify.com/mambalabs/linkedin-company-page-details
- LinkedIn Company Page Mapper with Social Profiles: https://apify.com/mambalabs/linkedin-company-presence-mapper
- Instagram Facebook Brand Presence Mapper with WhatsApp Links: https://apify.com/mambalabs/meta-brand-presence-mapper
- Outbound Stack Detector: https://apify.com/mambalabs/outbound-infrastructure-fingerprint
- Pinterest Brand Presence Mapper: https://apify.com/mambalabs/pinterest-brand-presence-mapper
- Property Owner Records from County Rolls with Absentee Flags: https://apify.com/mambalabs/property-owner-records
- Trustpilot Reputation Enricher, Star Breakdown and Review Trend: https://apify.com/mambalabs/review-platform-reputation-enricher
- Sanctions List Screening with Audit Record: https://apify.com/mambalabs/sanctions-list-screening
- SEC EDGAR Filings Search with 8-K Item Labels: https://apify.com/mambalabs/sec-edgar-filings-search
- SEC Form 4 Insider Trades with Percent of Holdings Traded: https://apify.com/mambalabs/sec-form4-insider-trades
- Spain Company Directory: Financials, Margins, and Officers: https://apify.com/mambalabs/spain-company-directory
- Influencer Talent Agency Lookup with Representation Status: https://apify.com/mambalabs/talent-agency-lookup
- TikTok Brand Presence Mapper: Domain to Account Stats: https://apify.com/mambalabs/tiktok-brand-presence-mapper
- UK Companies House Lookup with Distress Flag: https://apify.com/mambalabs/uk-companies-house-lookup
- Website Logo Finder, Dark Mode Logo and Brand Colors: https://apify.com/mambalabs/website-logo-finder
- Bulk WHOIS and RDAP Domain Age Lookup with Privacy Flag: https://apify.com/mambalabs/whois-domain-lookup
- Wikidata Company Facts: https://apify.com/mambalabs/wikidata-company-facts

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Company Data tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/company-data

## License

MIT
