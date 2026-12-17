# The Science of Longevity

**From Aging Mechanisms to Anti-Aging Practice**

An evidence-based popular-science book about why we age, which anti-aging methods are supported by evidence, and how to live longer and healthier.

> 中文书名：《长寿的科学：从衰老机制到抗衰实践》
> 中文版说明见 [README.zh-CN.md](README.zh-CN.md)

## Status

| Item | Status |
|------|--------|
| Chinese draft (`zh-CN`) | **Complete** — introduction + 6 parts / 52 chapters + conclusion + 7 appendices (~90,000 Chinese characters) |
| English translation (`en`) | Planned |
| Other languages | Planned |
| Website | **Built (static)** — four entries: 阅读全书 (`read/`), 长寿地图 (`bluezones.html`), 自律一周 (`map.html`), 知识图谱 (`knowledge.html`); deploy to `gh-pages` |
| PDF export (`zh-CN`) | Done — 193 pages (`build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf`; if locked by a viewer, the script writes `...-new.pdf`) |
| EPUB export | Planned |

## About the book

The book is organized around five questions:

1. **Why do we age?** — Part I: the hallmarks of aging, from DNA damage and telomeres to mitochondria, cellular senescence, inflammation, stem cells, the gut microbiome and the brain.
2. **Which anti-aging methods have evidence?** — Part II: caloric restriction and intermittent fasting, keto and protein restriction, rapamycin, metformin, NAD+ precursors, senolytics, hormones, supplements, exercise, sleep, cold/heat/light/oxygen therapies, dietary patterns, skin aging, the gut microbiome and frontier technologies.
3. **How can we live longer and healthier?** — Part III: healthspan first, modifiable risk factors, prescriptions for exercise, diet, sleep, psychology and social connection, screening and vaccines, chronic-disease management and social conditions.
4. **What matters at different ages?** — Part IV: 20–35, 35–50, 50–65, 65–80 and 80+.
5. **What can we learn from the rich, ordinary people and Blue Zones?** — Parts V–VI: inequality in longevity, what money can and cannot buy, and the world's longevity villages.

Every chapter ends with **Key Points** and **References**. Evidence levels (A–E) are used throughout. The book is written for general readers and **does not constitute medical advice**.

## Repository structure

```text
.
├── README.md                  # English overview (this file)
├── README.zh-CN.md            # Chinese overview
├── book.yaml                  # Book metadata and language status
├── content/
│   ├── zh-CN/                 # Simplified Chinese content (complete draft)
│   │   ├── README.md          # Chinese table of contents with links
│   │   ├── 00-introduction.md
│   │   ├── part1-aging-mechanisms/
│   │   ├── part2-anti-aging-approaches/
│   │   ├── part3-how-to-live-longer/
│   │   ├── part4-age-specific-strategies/
│   │   ├── part5-wealth-and-longevity/
│   │   ├── part6-blue-zones/
│   │   ├── 90-conclusion.md
│   │   └── appendices/
│   └── en/                    # English translation (planned, mirrors zh-CN)
├── scripts/
│   ├── build_book.py          # Merge a language into build/<lang>/full-book.md
│   ├── build_pdf.py           # Build the Chinese PDF via XeLaTeX
│   ├── build_site.py          # Generate static HTML pages under website/read/
│   ├── deploy_pages.py        # Push website/ to the gh-pages branch
│   └── check_content.py       # Validate chapter structure and numbering
├── assets/                    # Covers, images, fonts
├── docs/                      # Architecture, translation guide, roadmap
│   └── ci/validate.yml.example # CI workflow template
└── website/                   # Website plan and future site source
```

## Languages

| Language | Status | Path |
|----------|--------|------|
| 简体中文 (`zh-CN`) | Complete draft | [`content/zh-CN/`](content/zh-CN/) |
| English (`en`) | Planned | [`content/en/`](content/en/) |
| Other languages | Planned | `content/<lang>/` |

All translations mirror the same file paths and chapter numbering, so the website and build scripts can work across languages without special cases. See [docs/translation-guide.md](docs/translation-guide.md).

## Build

```bash
# Merge the Chinese chapters into one Markdown file
python scripts/build_book.py           # -> build/zh-CN/full-book.md

# Build the Chinese PDF (requires XeLaTeX with ctex)
python scripts/build_pdf.py            # -> build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf

# Regenerate the knowledge base JSON + Appendices F/G
python scripts/build_knowledge.py

# Generate the static website's book pages (requires markdown-it-py)
python scripts/build_site.py           # -> website/read/*.html

# Preview the static site
python -m http.server 8000 --directory website

# Publish website/ to the gh-pages branch (after enabling Pages on GitHub)
python scripts/deploy_pages.py

# Validate chapter count and required sections
python scripts/check_content.py
```

## Roadmap

See [docs/roadmap.md](docs/roadmap.md), [docs/architecture.md](docs/architecture.md) and [website/README.md](website/README.md).

## Sponsor / 赞助

This book and its website are free and open. If they are useful to you, you are welcome to support the ongoing work — multilingual translations, website maintenance, and content updates — via WeChat Pay or Alipay. Sponsorship comes with no promise of benefits and does not affect the independence of the content or its evidence standards. Thank you!

| 微信支付 | 支付宝 |
| :---: | :---: |
| <img src="website/assets/sponsor/weixin_pay.jpg" alt="微信支付" width="200"> | <img src="website/assets/sponsor/alipay.jpg" alt="支付宝" width="200"> |

## License

TBD. Until a license is selected, all rights reserved.
