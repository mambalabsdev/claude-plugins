"""Build Claude Plugin Directory bundles for the hosted Mamba Labs MCP connectors.

plugins/categories/<category>/  8 category plugins -> https://mcp.mambabuilt.com/c/<category>/mcp
plugins/servers/<slug>/         one plugin per server -> https://mcp.mambabuilt.com/<slug>/mcp
Each bundle: .claude-plugin/plugin.json (remote http MCP server, no local code), README.md, LICENSE, icon.png.
Usage: python3 scripts/build.py categories|servers
"""
import json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser('~/.mmg/manual-submits'))
VERSION = '1.0.0'
AUTHOR = {'name': 'Mamba Labs', 'email': 'labs@mambamindsetgrowth.com', 'url': 'https://mambabuilt.com'}
PRIVACY = 'https://mambabuilt.com/privacy'
TERMS = 'https://mambabuilt.com/terms'
SUPPORT = 'https://mambabuilt.com/contact'
LICENSE = open(os.path.join(ROOT, 'LICENSE')).read()

DATA_NOTE = ('Data handling: each tool runs a Mamba Labs Actor on Apify in your own Apify account. '
             'You sign in once through OAuth at mcp.mambabuilt.com by pasting your Apify API token (a free Apify account works). '
             'The connector sends your tool inputs (for example a company domain or a search term) to mcp.mambabuilt.com, '
             'which starts the run on Apify with your token and returns the results. It reads public web data only and writes nothing '
             'to your other accounts. Runs bill to your Apify account at each Actor\'s listed price; the connector itself is free. '
             'Privacy policy: %s' % PRIVACY)

CATS = [
    ('company-signals', 'Company Signals', 'Buying signals about target accounts: hiring, funding, tech stack, ads, news, launches, and change events read from public sources.'),
    ('company-data', 'Company Data', 'Turn a company name or domain into firmographics, identity, registry records, filings, social presence, and domain facts.'),
    ('people-and-outreach', 'People and Outreach', 'Find and qualify the people at an account, find and verify their email or phone, score fit, and push leads to a sequencer.'),
    ('lead-lists', 'Lead Lists', 'Build lists of companies and businesses from maps, directories, portfolios, marketplaces, and registries.'),
    ('jobs-and-hiring', 'Jobs and Hiring', 'Read job postings from job boards and company career pages, and check whether a posting is still live.'),
    ('social-and-creators', 'Social and Creators', 'Posts, comments, videos, and profiles from social platforms, plus creator discovery and creator changes.'),
    ('web-data', 'Web Data', 'Crawl, extract, transcribe, screenshot, and audit web pages, files, search results, and developer platforms.'),
    ('products-and-markets', 'Products and Markets', 'Product listings, prices, stock, reviews, app store data, travel fares, and market data.'),
]


def bundle(path, name, display, desc, url, homepage, keywords, icon_src):
    if os.path.exists(path):
        shutil.rmtree(path)
    os.makedirs(os.path.join(path, '.claude-plugin'))
    shutil.copy(icon_src, os.path.join(path, '.claude-plugin', 'icon.png'))
    rel = os.path.relpath(path, ROOT)
    manifest = {
        'name': name, 'displayName': display, 'version': VERSION, 'description': desc,
        'author': AUTHOR, 'homepage': homepage,
        'repository': 'https://github.com/mambalabsdev/claude-plugins', 'license': 'MIT',
        'keywords': keywords, 'icon': '.claude-plugin/icon.png', 'privacyPolicyUrl': PRIVACY,
        'mcpServers': {name: {'type': 'http', 'url': url}},
    }
    json.dump(manifest, open(os.path.join(path, '.claude-plugin', 'plugin.json'), 'w'), indent=2)
    open(os.path.join(path, 'LICENSE'), 'w').write(LICENSE)
    open(os.path.join(path, 'README.md'), 'w').write(
        '# %s\n\n%s\n\n## What it does\n\nThis plugin connects Claude to the hosted Mamba Labs MCP connector at %s. '
        'Nothing runs on your computer.\n\n## Setup\n\n1. Install the plugin.\n2. When Claude connects, sign in at mcp.mambabuilt.com and paste your Apify API token '
        '(https://console.apify.com/account/integrations). A free Apify account works.\n3. Ask Claude to use the tools.\n\n'
        '## Data it sends\n\n%s\n\n## Links\n\n- Docs: %s\n- Support: %s\n- Privacy: %s\n- Terms: %s\n- Source of this bundle: https://github.com/mambalabsdev/claude-plugins/tree/main/%s\n\n'
        '## License\n\nMIT\n' % (display, desc, url, DATA_NOTE, homepage, SUPPORT, PRIVACY, TERMS, rel))


def categories():
    for cid, title, desc in CATS:
        png = os.path.join(ROOT, 'icons_src', cid + '.svg.png')
        if not os.path.exists(png):
            subprocess.run(['qlmanage', '-t', '-s', '512', '-o', os.path.join(ROOT, 'icons_src'), os.path.join(ROOT, 'icons_src', cid + '.svg')], capture_output=True)
        bundle(os.path.join(ROOT, 'plugins', 'categories', cid), 'mamba-labs-' + cid, 'Mamba Labs ' + title,
               desc + ' Hosted MCP connector; runs bill to your own Apify account.',
               'https://mcp.mambabuilt.com/c/%s/mcp' % cid, 'https://mcp.mambabuilt.com/docs/' + cid,
               ['mcp', 'remote', 'apify', 'gtm', cid], png)
        print('built', cid)


def servers():
    import manual_submits as m
    logos = os.path.expanduser('~/.mmg/manual-submits/logos')
    n = 0
    for s in m.servers():
        slug = s['slug']
        icon = os.path.join(logos, slug + '.png')
        if not os.path.exists(icon):
            print('NO LOGO', slug)
            continue
        d = (s.get('description') or s['name']).strip()
        bundle(os.path.join(ROOT, 'plugins', 'servers', slug), 'mamba-labs-' + slug, 'Mamba Labs ' + s['name'],
               (d + ' Hosted MCP connector; runs bill to your own Apify account.')[:1000],
               'https://mcp.mambabuilt.com/%s/mcp' % slug, 'https://mambabuilt.com/servers/' + slug,
               ['mcp', 'remote', 'apify', slug], icon)
        n += 1
    print('built servers', n)


if __name__ == '__main__':
    {'categories': categories, 'servers': servers}[sys.argv[1]]()
