"""Generate static OEEex pages using only the Python standard library."""
import json
import re
from html import escape
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
BASE = 'https://www.open-geocomputing.org/OEEex/'
# Legacy fragment, filename, page title, search description
pages = {
    'homePage': ('index', 'Open Earth Engine Extension (OEEex)', 'Install OEEex for Chrome or Firefox and explore shortcuts, Python, Plotly and other tools for the Google Earth Engine Code Editor.'),
    'shortcuts': ('keyboard-shortcuts', 'Earth Engine keyboard shortcuts', 'Customize keyboard shortcuts in the Google Earth Engine Code Editor and review the default Mac shortcuts for saving and running scripts.'),
    'RunAll': ('run-all', 'Run all Earth Engine tasks', 'Start pending Google Earth Engine tasks together with the Run All button in the Code Editor task manager.'),
    'NightMode': ('night-mode', 'Earth Engine dark mode', 'Switch the Earth Engine Code Editor to a dark theme or follow your system settings across open tabs.'),
    'OEEL-Caching': ('oeel-caching', 'Open Earth Engine Library caching', 'Learn how OEEex caches Open Earth Engine Library files to speed up repeated script runs.'),
    'ManifestUpload': ('manifest-upload', 'Earth Engine manifest uploads', 'Import local data into Earth Engine by dragging a folder containing a manifest and its files into the Assets tab.'),
    'AutomaticExport': ('automatic-export', 'Automatic export (deprecated)', 'Learn why automatic export was retired and how to launch Earth Engine tasks with Run All instead.'),
    'AssetsAvailability': ('asset-availability', 'Asset availability (disabled)', 'Review the former Earth Engine asset availability feature and its limitations.'),
    'InsertFunctionSignature': ('function-signatures', 'Insert function signatures', 'Insert a function signature from the Earth Engine documentation into a script in the Code Editor.'),
    'OpenScriptInNewTab': ('open-script', 'Open scripts in new tabs', 'Open an Earth Engine script in another browser tab while keeping your current editor open.'),
    'Plotly': ('plotly', 'Plotly charts in Google Earth Engine', 'Display interactive Plotly figures in the Earth Engine Code Editor and explore chart examples.'),
    'EditorFont': ('editor-font', 'Earth Engine editor fonts', 'Change the font in the Google Earth Engine Code Editor using the OEEex browser extension settings.'),
    'jsonCopy': ('copy-json', 'Copy JSON from Earth Engine', 'Copy computed JSON to the clipboard by double-clicking its display button in the Earth Engine console.'),
    'externalDocLink': ('documentation-links', 'Earth Engine documentation links', 'Open external Earth Engine documentation and examples directly from the Code Editor.'),
    'ErrorConsoleHeader': ('console-errors', 'Earth Engine console error alerts', 'See when scripts report errors through a color change in the console header, even while using the Inspector.'),
    'Python': ('python', 'Python in the Earth Engine Code Editor', 'Run Python scripts, import modules and use Python packages alongside JavaScript in the Google Earth Engine Code Editor.'),
    'PlanetLab': ('planetlab', 'PlanetLab imagery (deprecated)', 'Read about the retired PlanetLab image management integration and why it was disabled.'),
    'AI': ('ai', 'AI tools for Google Earth Engine', 'Configure AI tools in OEEex to generate, explain and edit Earth Engine scripts and help correct errors.'),
    'About': ('about', 'About the Open Earth Engine Extension', 'Explore the origins, goals and contributors of the open-source OEEex browser extension for Google Earth Engine.'),
    'PrivacyPolicy': ('privacyPolicy', 'OEEex privacy policy', 'Read how the Open Earth Engine Extension handles locally stored settings and data.'),
}


def filename(key):
    return pages[key][0] + '.html'


def canonical(key):
    return BASE if key == 'homePage' else BASE + filename(key)


def metadata(key):
    _, title, description = pages[key]
    title += ' | OEEex Docs'
    url = canonical(key)
    data = {'@context': 'https://schema.org', '@type': 'WebPage' if key in
            ('homePage', 'About', 'PrivacyPolicy') else 'TechArticle',
            'name': title, 'description': description, 'url': url, 'inLanguage': 'en'}
    return f'''<title>{escape(title)}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{'website' if data['@type'] == 'WebPage' else 'article'}">
<script type="application/ld+json">{json.dumps(data)}</script>'''


template = (SOURCE / 'docs.html').read_text()
articles = dict(re.findall(r'<article id="([^"]+)">(.*?)</article>', template, re.S))
assert set(articles) == set(pages) - {'PrivacyPolicy'}
header = template.split('<article')[0]
footer = '<footer>' + template.split('<footer>')[1]
for key in pages:
    if key == 'PrivacyPolicy':
        html = (SOURCE / 'privacy.html').read_text()
    else:
        html = header + f'<article id="{key}">{articles[key]}</article>\n' + footer
        if key != 'homePage':
            html = html.replace('<header class="home">', '<header class="compact">')
        def link(match):
            target = match['target']
            attrs = ''
            if match['prefix'] in ('<a', '<a class="section"') and match.start() < html.index('<main '):
                attrs = f' data-id="{target}" data-title="{escape(pages[target][1])}"'
                if key == target:
                    attrs += ' aria-current="page"'
            return f'{match["prefix"]}{attrs} href="{filename(target)}"'

        html = re.sub(r'(?P<prefix><a[^>]*) href="#(?P<target>[^"]+)"',
                      lambda m: link(m) if m['target'] != 'content' else m[0], html)
        html = re.sub(r'<details>.*?</details>', lambda m: m[0].replace('<details>', '<details open>')
                      if 'aria-current' in m[0] else m[0], html, flags=re.S)
    (ROOT / filename(key)).write_text(html.replace('<!-- metadata -->', metadata(key)))

urls = ''.join(f'  <url><loc>{canonical(key)}</loc></url>\n' for key in pages)
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + urls + '</urlset>\n')
