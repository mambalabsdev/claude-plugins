# Mamba Labs Creator and Brand Research

Research creators and brands: find creators by niche and the agency that represents them, the newsletters a brand sponsors, a company's social accounts, logo, events, and publishing cadence, and the journalists who cover a topic.

Most tools read company websites, news sites, newsletter archives, or official APIs (the Bluesky AT Protocol API and the Dailymotion Data API), or combine several sources. Four tools read one platform's public pages: YouTube, Substack, Threads, and TikTok.

## What it does

This plugin connects Claude to the official Apify MCP server at https://mcp.apify.com, limited to 14 Mamba Labs Actors. Nothing runs on your computer.

- Publishing Frequency Tracker: Blog Cadence and Trend: https://apify.com/mambalabs/blog-publishing-frequency
- Bluesky Brand Presence Mapper with Posting Activity: https://apify.com/mambalabs/bluesky-brand-presence-mapper
- Company Social Presence Mapper, With Total Audience: https://apify.com/mambalabs/company-social-presence-mapper
- Influencer Search: TikTok, Instagram, YouTube and 4 More: https://apify.com/mambalabs/creator-finder
- Dailymotion Video Search with Views per Day and Like Rate: https://apify.com/mambalabs/dailymotion-video-search
- Event Presence Index: Conferences a Company Attends: https://apify.com/mambalabs/event-presence-index
- Journalist and Media List Builder: Reporters by Recent Coverage: https://apify.com/mambalabs/journalist-media-list-builder
- Newsletter Sponsor Tracker: https://apify.com/mambalabs/newsletter-sponsor-tracker
- Substack Scraper: Newsletters, Posts, and Publishing Cadence: https://apify.com/mambalabs/substack-scraper
- Influencer Talent Agency Lookup with Representation Status: https://apify.com/mambalabs/talent-agency-lookup
- Threads Profile and Posts with Engagement Rate: https://apify.com/mambalabs/threads-profile-posts
- TikTok Video Stats with Engagement Rate: https://apify.com/mambalabs/tiktok-video-stats
- Website Logo Finder, Dark Mode Logo and Brand Colors: https://apify.com/mambalabs/website-logo-finder
- YouTube Channel from Company Domain with Upload Cadence: https://apify.com/mambalabs/youtube-channel-transcript-extractor

## Setup

1. Install the plugin.
2. When Claude connects, your browser opens apify.com. Sign in to your Apify account and approve access. A free Apify account works.
3. Ask Claude to use one of the Creator and Brand Research tools.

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
- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/plugins/categories/social-and-creators

## License

MIT
