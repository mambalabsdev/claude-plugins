# Mamba Labs Web Data

Read and audit the pages, files, and domains you give it: pull fields and text from PDFs and images, find a company's key pages, audit accessibility and AI agent readiness, and look up archived page versions, patents, package adoption, and search demand.

Every tool only reads. It fetches the addresses, files, or domains you give it, or a public API, and never signs in, clicks, types, or sends a form on a site. Most tools read company websites, files you point to, or open APIs (npm, PyPI, Tatoeba, and the Internet Archive). Four tools read one platform's public pages: Google Patents, Semrush, YouTube search suggestions, and ESPN tennis results.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 13 Mamba Labs Actors. Nothing runs on your computer.

- Agent Accessibility Auditor, With the Top Fix per Site: https://apify.com/mambalabs/agent-accessibility-auditor
- Business PDF Field Extractor: Invoices, POs, and Contracts: https://apify.com/mambalabs/business-pdf-field-extractor
- Google Patents Search with Expiry and Owner Grouping: https://apify.com/mambalabs/google-patents-search
- Image and PDF OCR: https://apify.com/mambalabs/image-pdf-ocr
- npm and PyPI Package Adoption and Vulnerability Check: https://apify.com/mambalabs/npm-pypi-package-adoption
- Page Finder and Extractor: https://apify.com/mambalabs/page-finder-extractor
- Semrush Domain Metrics with 3 Month Trends and Competitor Gap: https://apify.com/mambalabs/semrush-domain-metrics
- Tatoeba Sentences and Audio with Learner Length Bands: https://apify.com/mambalabs/tatoeba-sentences
- Tennis Match Data with Set and Game Stats: https://apify.com/mambalabs/tennis-match-data
- Wayback Machine Snapshots with Change Size: https://apify.com/mambalabs/wayback-machine-snapshots
- Website Accessibility Checker, WCAG 2.2 AA, Fix List: https://apify.com/mambalabs/wcag-accessibility-audit
- Website Logo Finder, Dark Mode Logo and Brand Colors: https://apify.com/mambalabs/website-logo-finder
- YouTube Keyword Suggestions, Cross Checked on Google: https://apify.com/mambalabs/youtube-keyword-suggestions

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Web Data tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/web-data

## License

MIT
