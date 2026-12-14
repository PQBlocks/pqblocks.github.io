# PQBlocks images

Every logo, icon, banner and share image, generated from one source: [`svg/logo.svg`](svg/logo.svg).

**Mark:** hollow blocks on the top-left to bottom-right diagonal, solid blocks on the other diagonal. A solid block is exactly the size of the inside of a hollow block (15 of 18 units, same corner radius, gap 3). Gradient `#22d3ee` to `#a78bfa`.

| Folder | What is in it | Typical use |
|---|---|---|
| `svg/` | `logo.svg`, `banner-dark.svg`, `banner-light.svg`, `og-image.svg` (sources) | Edit these, never the generated files |
| `png/` | `logo-N.png` transparent (16 to 1024), `logo-dark-N.png`, `logo-light-N.png` (256, 512, 1024) | Docs, slides, README images |
| `icons/` | `favicon.ico`, `favicon-16/32/48.png`, `apple-touch-icon-180.png`, `icon-192/512.png`, `maskable-512.png`, `avatar-500/1024.png`, `plugin-icon-512.png` | Browser, phone and app icons; GitHub org avatar; plugin directory icon |
| `social/` | `og-image-1200x630.png`, `github-social-preview-1280x640.png` | Link previews; repo social preview (Settings, Social preview) |
| `banners/` | `banner-dark` and `banner-light` as SVG and PNG (1280x320, 2560x640) | README headers |

`avatar-*` and `maskable-512` have a margin so a circular crop does not cut the mark.

## Regenerate and replace everywhere

Needs `rsvg-convert` (librsvg) and Python 3.

```bash
python3 images/generate.py                    # rebuild everything under images/
python3 images/generate.py --apply            # also update the served files in docs/
python3 images/generate.py --apply --profile ../.github --mcp ../pqblocks-mcp
```

`--profile` rewrites the two banners in a clone of `PQBlocks/.github`; `--mcp` rewrites `assets/pqblocks-logo-400.png` in a clone of `PQBlocks/pqblocks-mcp`. Commit and push those repos afterwards.

Uploads that cannot be scripted: the GitHub org avatar (`icons/avatar-1024.png`), each repo's social preview, and the plugin directory icon (`icons/plugin-icon-512.png`).
