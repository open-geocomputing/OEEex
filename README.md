# OEEex documentation

This branch serves the [extension documentation](https://www.open-geocomputing.org/OEEex/) from static HTML. Open `index.html` locally to preview the site. The layout follows OpenEarthEngineLibrary’s published documentation.

## Edit and rebuild

1. Edit articles and navigation in `_source/docs.html` or the standalone policy in `_source/privacy.html`. List feature links from shortest to longest by label. Keep article IDs stable for old bookmarks.
2. Maintain page filenames, titles and descriptions in `_source/build.py`.
3. Run `python3 _source/build.py` from the repository root and commit the generated HTML and `sitemap.xml` with the sources. The generator uses the Python standard library.

Each guide has a standalone URL, canonical link, Open Graph metadata and JSON-LD. The [sitemap](https://www.open-geocomputing.org/OEEex/sitemap.xml) lists the public URLs. Navigation and article text work without JavaScript. Search, the mobile menu and old fragment links such as `#RunAll` use `doc.js`.

Before publishing, check search with the slash key, browser history, narrow screens and system dark mode.

## Machine-readable documentation

The same build regenerates the Markdown guide index in `llms.txt`, the complete Markdown reference in `llms-full.txt`, and `doc.json`. The JSON object uses stable article IDs as keys and includes each title, description, canonical URL and Markdown body. Commit these files with the HTML after editing a guide.

The shared header in `_source/docs.html` places the Chrome and Firefox install buttons above GitHub. The build also includes the installation links in the text and JSON guides.

The Chrome and Firefox button icons come from [Font Awesome Free 6.7.2](https://fontawesome.com/) by Fonticons, Inc. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Their fill matches the button text.
