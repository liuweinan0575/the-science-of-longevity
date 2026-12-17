# Website — design & interactive prototype

This directory contains the website plan **and a working static prototype** for
_The Science of Longevity_.

## Preview the prototype

From the repository root:

```bash
python -m http.server 8000 --directory website
```

Then open:

- Home: <http://localhost:8000/index.html>
- Interactive map: <http://localhost:8000/map.html>

> Open through the local server (not `file://`), because the map page fetches
> `data/regions.json` and `vendor/countries-110m.json`.

## What is implemented (v0.1 prototype)

```text
website/
├── index.html              # landing page: hero, book intro, map CTA, structure
├── map.html                # interactive world map / globe + region panel
├── assets/
│   ├── style.css           # shared design system (warm paper + forest green)
│   └── map.js              # D3 globe + flat map, markers, region panel
├── data/
│   └── regions.json        # 14 sample regions, including Hangzhou & Blue Zones
├── vendor/
│   ├── d3.min.js
│   ├── topojson-client.min.js
│   └── countries-110m.json
└── README.md
```

### Map page features

- **Two views**: a draggable 3D globe (orthographic projection) and a flat
  world map (Natural Earth projection, with zoom & pan).
- **14 clickable regions** with climate-colored markers:
  Hangzhou, Okinawa, Sardinia, Ikaria, Nicoya, Loma Linda, Beijing, Singapore,
  Dubai, Lhasa, London, Helsinki, Sydney, Cape Town.
- **Region chips** for quick selection; clicking a chip in globe view rotates
  the globe to that region.
- **Side panel**: region summary, climate, tags, season-by-season cards
  (activity / diet / fasting & hydration), local note, source.
- **Hangzhou case**: includes a link to Appendix E
  (`content/zh-CN/appendices/E-a-week-of-self-discipline.md`).
- No build step required: plain HTML/CSS/JS with vendored D3 + TopoJSON.

## Region data schema (`data/regions.json`)

```json
{
  "meta": {
    "title": "...",
    "version": "0.1.0",
    "updated": "2026-12-17",
    "disclaimer": "...",
    "default_region": "hangzhou"
  },
  "regions": [
    {
      "id": "hangzhou",
      "name": "杭州",
      "name_en": "Hangzhou",
      "country": "中国",
      "coords": [120.17, 30.25],
      "climate_key": "humid-subtropical",
      "climate": "亚热带季风气候（湿热 / 湿冷）",
      "tags": ["梅雨", "高温高湿", "湿冷", "西湖绿道"],
      "summary": "一句话建议",
      "seasons": [
        {
          "label": "春（3–5 月）",
          "activity": "……",
          "diet": "……",
          "fasting": "……"
        }
      ],
      "note": "本地提醒",
      "source": "本书附录 E"
    }
  ]
}
```

`climate_key` values used by the prototype:
`humid-subtropical`, `mediterranean`, `tropical`, `arid`, `boreal`,
`temperate-oceanic`, `continental`, `highland`.

### Adding a new region

1. Append an entry to `regions` in `data/regions.json` (or move to one file
   per region later if the list grows).
2. Pick an existing `climate_key` (or add a new one and a color in
   `assets/map.js`).
3. Keep `coords` as `[longitude, latitude]`.
4. Reload `map.html` — the marker, chip, legend and panel appear automatically.

## Site design

### Pages (planned full site)

| Route | Purpose |
|---|---|
| `/` (`index.html`) | Landing: hero, book introduction, map CTA, structure overview |
| `/map/` (`map.html`) | Interactive world map / globe with region advice |
| `/read/` (future) | Full book reader with sidebar TOC (VitePress or Astro Starlight) |
| `/about/` (future) | About the book, licenses, contributors |
| `/en/`, `/zh-CN/` | Locale switch when translations are ready |

### Visual direction

- Warm paper background (`#f6f2e8`), forest green accent (`#1f5c45`),
  amber highlights (`#bf7d3b`), serif headings + sans body.
- Editorial, book-like, calm; mobile-first and keyboard accessible.
- Map colors encode climate zones; region detail is a readable card rather
  than a dense popup.

### Interaction flow for the map

1. User lands on `map.html`: globe is centered on the default region
   (Hangzhou) and the side panel is pre-filled.
2. Drag rotates the globe; click a marker / chip selects a region and updates
   the panel.
3. Toggle to flat map: zoom/pan to explore; markers remain clickable.
4. Panel shows four-season guidance and links back to Appendix E for Hangzhou.

## Future roadmap

- [ ] Move region content to per-region Markdown/JSON files with i18n fields
      (`zh-CN`, `en`).
- [ ] Add more cities/regions and a search box.
- [ ] Add a "3D globe or flat map" preference stored in `localStorage`.
- [ ] Integrate with the book reader: link each chapter and appendix.
- [ ] Consider Three.js / globe.gl for a richer globe with country textures
      (current D3 orthographic globe is lightweight and works offline).
- [ ] Build pipeline (VitePress or plain static) + GitHub Pages deployment.
- [ ] Language switcher and translation status.

## Data source note

The regional suggestions are popular-science guidance derived from the book's
framework (Appendix E); they are **not medical advice**. Seasonal advice is
general and should be adapted to individual health conditions and local
weather warnings.
