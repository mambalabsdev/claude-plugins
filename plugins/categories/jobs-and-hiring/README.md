# Mamba Labs Jobs and Hiring

Read job postings from job boards and company career pages, and check whether a posting is still live.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 9 Mamba Labs Actors. Nothing runs on your computer.

- Cutshort Jobs Scraper with Company Hiring Volume: https://apify.com/mambalabs/cutshort-jobs-scraper
- Foundit Jobs Search with Applicants per Day: https://apify.com/mambalabs/foundit-jobs-search
- Hacker News Who Is Hiring Jobs with Apply ATS: https://apify.com/mambalabs/hn-who-is-hiring-jobs
- Internshala Jobs and Internships with Monthly Pay in INR: https://apify.com/mambalabs/internshala-jobs-internships
- Job Posting Liveness Checker: Live, Closed, or Stale: https://apify.com/mambalabs/job-posting-liveness-checker
- Remote Job Boards Feed with Who Can Apply Filters: https://apify.com/mambalabs/remote-job-boards-feed
- StepStone Jobs with Days Online and Yearly Salary: https://apify.com/mambalabs/stepstone-jobs
- XING Jobs Scraper with New Job Tracking: https://apify.com/mambalabs/xing-jobs-scraper
- Y Combinator Startup Jobs with Founder LinkedIn URLs: https://apify.com/mambalabs/yc-startup-jobs

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Jobs and Hiring tools.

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
