# Website (planned)

This directory will contain the static site source for the book. The planned stack is **VitePress** (Vue-powered static site generator), which supports:

- multi-language locales (`zh-CN`, `en`, ...);
- sidebar navigation generated from the chapter structure;
- full-text search;
- dark mode and responsive reading layout;
- deployment to GitHub Pages / Cloudflare Pages / Vercel.

## Planned structure

```text
website/
├── README.md
├── package.json              # future: vitepress scripts
├── .vitepress/
│   ├── config.mts            # locales, sidebar, search, theme
│   └── theme/                # custom theme (optional)
├── zh-CN/                    # generated / synced from content/zh-CN
├── en/                       # generated / synced from content/en
└── public/                   # static assets (cover, favicon, images)
```

## Content flow

`content/<lang>/` remains the single source of truth. A future script (e.g. `scripts/sync_site.py`) will copy or map the Markdown chapters into VitePress page directories and generate the sidebar from `book.yaml`. Do not edit content inside `website/` directly.

## URL plan

- Chinese home: `/zh-CN/` (or `/` if zh-CN is the default locale)
- English home: `/en/`
- Chapter page: `/<lang>/<part>/<chapter-slug>` e.g. `/zh-CN/part1-aging-mechanisms/01-what-is-aging`

## Next steps

1. Scaffold VitePress project in this directory.
2. Add a sync script that turns `content/zh-CN/*.md` into site pages and builds the sidebar.
3. Add language switcher and locale config.
4. Configure GitHub Actions deployment (once the repo is public).
5. Add PDF/EPUB download links after the ebook export pipeline is ready.

See [../docs/architecture.md](../docs/architecture.md) for the overall design.
