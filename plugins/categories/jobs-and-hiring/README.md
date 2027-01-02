# Mamba Labs Hiring Research

Research hiring at target companies: the roles a company has open on its own careers page and hiring system, how fast it is hiring, which companies hire for a role, whether a posting is still live, and which people programs it publishes.

Most tools read company websites and the public job APIs of hiring systems (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and others), or combine several sources. Three tools read one job board: Hacker News Who Is Hiring, StepStone, and Y Combinator Work at a Startup.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 11 Mamba Labs Actors. Nothing runs on your computer.

- Company Change Event Feed with Top Change Digest: https://apify.com/mambalabs/company-change-event-feed
- Company Discovery List Builder: Hiring Tier and Job Share: https://apify.com/mambalabs/company-discovery-list-builder
- GTM Hiring Signal Scraper: Role Mix and Velocity: https://apify.com/mambalabs/gtm-hiring-signal-scraper
- Hacker News Who Is Hiring Jobs with Apply ATS: https://apify.com/mambalabs/hn-who-is-hiring-jobs
- Job Board Keyword Signal Scanner: https://apify.com/mambalabs/job-board-keyword-signal-scanner
- Job Posting Liveness Checker: Live, Closed, or Stale: https://apify.com/mambalabs/job-posting-liveness-checker
- Page Finder and Extractor: https://apify.com/mambalabs/page-finder-extractor
- Remote Job Boards Feed with Who Can Apply Filters: https://apify.com/mambalabs/remote-job-boards-feed
- StepStone Jobs with Days Online and Yearly Salary: https://apify.com/mambalabs/stepstone-jobs
- Workplace Program Detector: ERG, DEI, Wellbeing, Leave: https://apify.com/mambalabs/workplace-program-detector
- Y Combinator Startup Jobs with Founder LinkedIn URLs: https://apify.com/mambalabs/yc-startup-jobs

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Hiring Research tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/jobs-and-hiring

## License

MIT
