# Nuri Design System — archive

Complete offline archive of the **Nuri Design System** styleguide
(styleguide id `53191`, team `Nuri`), taken on 6 December 2026 so the previous
documentation subscription could be cancelled without losing anything.

**Browse it: <https://nuri-com.github.io/nuri-design-system-archive/>**
**Repository: <https://github.com/nuri-com/nuri-design-system-archive>**

The archive is self-contained. Every page exists as markdown, as HTML and as a
full-page render, every design block exists as image, thumbnail and Figma
inspector JSON, and every link inside the archive resolves locally.

## Start here

| If you want | Open |
|---|---|
| The table of contents | `INDEX.md` or the site root |
| One page as text | `pages/<navigation>/<category>/<id>-<slug>/index.md` |
| One page as it looked | `render/<navigation>/<category>/<id>-<slug>/page.png` |
| One page for printing | `render/<navigation>/<category>/<id>-<slug>/page.pdf` |
| Every file with size and path | `files.html` |
| The raw source data | `raw/pages.json`, `raw/blocks.json`, `raw/styleguide_details.json` |

## What is in here

| Path | Content |
|---|---|
| `INDEX.md` | Table of contents: every page with navigation, category, id and block count |
| `pages/<navigation>/<category>/<id>-<slug>/index.md` | One markdown file per page: text, tables, images, plus a table of every design asset on that page |
| `pages/<navigation>/<category>/<id>-<slug>/index.html` | The same page as HTML, used by the site |
| `pages-raw/<id>-<slug>.md` | The same pages rebuilt from the raw editor deltas, independent of the markdown export |
| `render/<navigation>/<category>/<id>-<slug>/page.pdf` | Full-page PDF of the archived page |
| `render/.../page.png`, `page-2.png`, … | Full-page screenshot; pages taller than 16000 px are split into parts |
| `assets/blocks/<block-id>/<version-id>__image.png` | Figma render of every design block version (743 files) |
| `assets/blocks/<block-id>/<version-id>__thumb.png` | Thumbnail of the same block (743 files) |
| `assets/blocks/<block-id>/<version-id>__data.json` | Figma inspector JSON: layers, styles, positions (743 files) |
| `assets/uploads/` | Images uploaded straight into page content (120 files) |
| `assets/mcp/` | Page images referenced by the markdown export (822 files) |
| `assets/zhapp/` | Template graphics used by the pages |
| `raw/pages.json` | Every page with its full editor delta and document tree |
| `raw/blocks.json` | Every design block with all its versions and metadata |
| `raw/styleguide_details.json` | Styleguide metadata, navigation, categories, theme settings |
| `mcp/get-page-all.json` | Markdown export, one entry per page id |
| `mcp/list-pages.json` | Navigation hierarchy from the export |
| `mcp/asset_map.json` | Maps the `local-image://<sha>` markers in the export to local files |
| `assets_manifest.json` | Every downloaded file with byte size and sha256 |
| `inventory.json` | Page inventory: ids, uids, tabs, block counts |
| `render_report.json` | Result of every page render: height, image count, file sizes |
| `index.html`, `files.html`, `site.css` | The GitHub Pages site, published from the repository root |
| `tools/` | The scripts that build and verify this archive |

## Numbers

- 69 pages with content, 107 tabs, 21 categories, 5 navigation entries
- 10 further pages exist in the navigation tree but hold no content; they redirected to the styleguide home
- 228 design blocks, 843 block versions, all from Figma libraries
- 2351 files downloaded from the block and upload APIs (202 MiB), 0 failures
- 822 page images referenced by the markdown export
- 69 full-page PDF renders and 69 full-page PNG renders
- more than 6300 internal links, all verified

## How it was taken

1. The public share link exposed the styleguide without login. The viewer API
   was called with the token the page itself uses, which returns every page
   including the hidden ones.
2. Every block version carried signed storage URLs for its image, thumbnail and
   Figma inspector JSON. All of them were downloaded.
3. The MCP server of the tool was connected through its OAuth flow (dynamic
   client registration, PKCE, guest login for team `nuri`) and the page export
   was called for every page id, giving clean markdown.
4. `tools/build_site.py` merged the export, the raw deltas and the asset tables
   into the browsable page tree.
5. `tools/render_local.py` rendered every archived page to a full-page PDF and
   PNG with headless Chromium, so the renders match this repository.
6. `tools/build_html.py` built the site and `tools/check_links.py` verified
   every relative link.

Afterwards every reference to the source service was removed: its URLs, its
storage buckets, its custom domain and its name. The archive now links only to
itself, to Figma sources and to the public Nuri sites that the pages referenced.

## Known gaps

- Four pages had a broken markdown export on the server side (1322106 Layout,
  1867980 Icons, 2246137 List Group, 2610105 Choice Chips). Their pages were
  rebuilt from the raw editor deltas, so no content is missing.
- One page image could not be fetched from the source service
  (sha256 `880461c64786…`, page 1322108). Its place in the page is marked.
- The source share link still answered with HTTP 200 on the day of the archive.
  Cancelling the subscription does not necessarily take the public link down;
  delete the styleguide or revoke the share link in the old account if it must
  disappear.

## Not included

- **Releases**: the plan did not offer them, so there were none to lose.
- **Design token sets**: none were linked to this styleguide.
- **Drafts**: only published content was reachable. Anything still in draft in
  the editor is not in this archive.
- **Comments and page analytics**: not exposed by the viewer or the export.

## Rebuilding the site

```
python3 tools/build_site.py     # markdown pages, pages-raw, INDEX.md
python3 tools/build_html.py     # HTML pages, index.html, files.html, site.css
python3 tools/check_links.py    # verify every relative link
python3 tools/render_local.py   # re-render PDFs and PNGs with headless Chromium
```

`render_local.py` needs Chromium and the `websockets` and `Pillow` packages.

## Re-importing

The archive has no import path back into a hosted tool. Practical routes:

- Use `pages/**/index.md` and `pages/**/index.html` as the content source.
- Re-link the Figma libraries and re-upload `assets/blocks/**` if only the visuals are needed.
- Keep `raw/*.json` as the authoritative source: it is the editor's own data structure.
- `assets_manifest.json` carries the sha256 of every downloaded file, so an
  import can be verified against what was archived.

## Security

The OAuth token, the refresh token and the viewer session token were never
committed and were deleted from the working copy after the export. The
repository contains no credentials.
