# 仓库架构与目录规划

## 1. 设计目标

这个仓库不只存放一本书的初稿，还要支持后续的：

1. **多语言版本**：`zh-CN`、`en`，以及未来可能加入的其他语言。
2. **网站发布**：把各章节渲染为静态网站（含语言切换、目录导航、搜索）。
3. **电子书打包**：将单一语言合并为完整 Markdown，再导出 HTML / PDF / EPUB。
4. **长期维护**：章节文件独立、编号稳定，便于逐章翻译、修订和校对。

核心原则：**内容与呈现分离**。`content/` 是唯一内容来源；`website/`、`scripts/` 只负责呈现和构建。

## 2. 目录结构

```text
the-science-of-longevity/
├── README.md                  # 英文项目说明
├── README.zh-CN.md            # 中文项目说明
├── book.yaml                  # 书籍元数据（书名、语言、卷章数量、状态）
├── .gitignore
├── content/
│   ├── zh-CN/                 # 简体中文（初稿已完成）
│   │   ├── README.md          # 中文目录（带章节链接）
│   │   ├── 00-introduction.md
│   │   ├── part1-aging-mechanisms/          # 12 章
│   │   │   ├── 01-what-is-aging.md
│   │   │   └── ...
│   │   ├── part2-anti-aging-approaches/     # 17 章
│   │   ├── part3-how-to-live-longer/        # 9 章
│   │   ├── part4-age-specific-strategies/   # 6 章
│   │   ├── part5-wealth-and-longevity/      # 4 章
│   │   ├── part6-blue-zones/                # 4 章
│   │   ├── 90-conclusion.md
│   │   └── appendices/
│   │       ├── A-healthspan-self-assessment.md
│   │       ├── B-screening-by-age.md
│   │       ├── C-evidence-cheatsheet.md
│   │       ├── D-references-and-reading.md
│   │       └── E-a-week-of-self-discipline.md
│   └── en/                    # 英文（计划中，路径与 zh-CN 完全镜像）
├── website/                   # 完整静态网站（可直接发 GitHub Pages）
│   ├── index.html             # 首页
│   ├── map.html               # 世界地图 / 地球（可点击地区）
│   ├── read/                  # 全书静态阅读页（由 build_site.py 生成）
│   │   ├── index.html         # 全书目录
│   │   ├── full.html          # 单页全文
│   │   ├── 00-introduction.html
│   │   ├── part1-.../ ...     # 52 章
│   │   ├── 90-conclusion.html
│   │   └── appendices/
│   ├── assets/style.css
│   ├── assets/map.js
│   ├── data/regions.json      # 14 个示例地区（含杭州）
│   ├── vendor/                # d3 / topojson / countries-110m.json
│   └── README.md
├── scripts/
│   ├── build_book.py          # 合并单语言全书
│   ├── build_pdf.py           # 生成中文 PDF（XeLaTeX + ctex）
│   ├── build_site.py          # 生成 website/read/ 静态阅读页
│   ├── deploy_pages.py        # 把 website/ 推送到 gh-pages 分支
│   └── check_content.py       # 校验目录、章节数与必备小节
├── assets/
│   ├── cover/                 # 封面图
│   ├── images/                # 正文插图（未来）
│   └── fonts/                 # 字体（如需）
└── docs/
    ├── architecture.md        # 本文件
    ├── translation-guide.md   # 翻译规范与术语表
    ├── roadmap.md             # 路线图
    └── ci/
        └── validate.yml.example   # GitHub Actions 校验模板（移到 .github/workflows/ 后启用）
```

## 3. 文件命名约定

- 所有章节文件使用 **ASCII 英文 slug**，不随语言改变；翻译只改内容，不改路径。
- 章号前缀决定顺序：`00-introduction.md` → `01`–`52` → `90-conclusion.md`。
- 篇目录固定为：

| 篇目录 | 章号 | 章数 |
|---|---|---|
| `part1-aging-mechanisms` | 01–12 | 12 |
| `part2-anti-aging-approaches` | 13–29 | 17 |
| `part3-how-to-live-longer` | 30–38 | 9 |
| `part4-age-specific-strategies` | 39–44 | 6 |
| `part5-wealth-and-longevity` | 45–48 | 4 |
| `part6-blue-zones` | 49–52 | 4 |

- 附录：`appendices/A-…md` 到 `appendices/D-…md`。
- 未来插入新章时，尽量追加在篇末并顺延编号；若必须插入中间，需要同步更新 `book.yaml`、`check_content.py`、`content/<lang>/README.md` 和正文中的交叉引用。

## 4. 章节格式约定

```markdown
# 第 N 章 标题

（引入段落）

## N.1 小节标题

正文……

## 本章要点

- ……

## 参考文献

- Author, A. (Year). Title. *Journal*, volume(issue), pages.
```

- 每章必须有一个 H1 标题、`## 本章要点` 和 `## 参考文献`（英文版对应 `## Key Points` / `## References`）。
- 正文引用采用「作者—年份」夹注，例如 `（López-Otín et al., 2023）`。
- 证据等级使用 A–E，定义在导论中。
- 图片放在 `assets/images/` 下，按 `partX/fig-XX.png` 命名，正文中使用相对路径引用（具体规则在制作网页时确定）。

## 5. 元数据：`book.yaml`

`book.yaml` 记录：

- 两种语言的书名、版本、状态；
- 语言列表与内容路径；
- 卷章结构（各篇章数）；
- 附录列表；
- 网站框架与构建输出路径。

构建脚本和未来的网站生成脚本都可以读取它。

## 6. 网站规划

- **当前静态站点（已生成）**：`website/` 是完整纯静态站点：首页（`index.html`）、互动世界地图/地球（`map.html`）、全书阅读页（`read/`，59 个章节/附录页面 + 目录 + 单页全文）。阅读页由 `scripts/build_site.py` 从 `content/zh-CN/` 生成；地图为本地 D3 + TopoJSON，包含 14 个示例地区（杭州、蓝区及不同气候带城市）和地区建议卡。在仓库根目录运行 `python -m http.server 8000 --directory website` 即可预览。详见 `website/README.md`。
- **框架**：VitePress（静态站点生成，原生支持多语言 locale、侧边栏、全文搜索、深色模式）。
- **内容来源**：`content/<lang>/` 为单一来源；网站不复制内容，而是通过脚本将 `content/` 同步/映射到 VitePress 的页面目录，并生成侧边栏。
- **URL 规划**：
  - 中文：`/zh-CN/`（默认语言可放在根路径或 `/zh-CN/`）。
  - 英文：`/en/`。
  - 章节：`/<lang>/<part>/<chapter-slug>`，例如 `/zh-CN/part1-aging-mechanisms/01-what-is-aging`。
- **功能优先级**：
  1. 书籍首页 + 目录 + 章节页；
  2. 语言切换与术语一致；
  3. 侧边栏/上一篇/下一篇；
  4. 全文搜索；
  5. 在线阅读体验（字体、行距、深色模式）；
  6. 下载 PDF/EPUB。
- **部署**：`scripts/deploy_pages.py` 把 `website/` 推送到 `gh-pages` 分支；在 GitHub 仓库 Settings → Pages 选择 `gh-pages` 分支 `/` 即可。当前主仓库为私有 + GitHub Free，启用 Pages 前需要把仓库设为公开（或另建公开站点仓库）。

## 7. 构建与校验

```bash
python scripts/build_book.py          # 生成 build/zh-CN/full-book.md
python scripts/build_pdf.py           # 生成 build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf
python scripts/check_content.py       # 检查章节数、编号、必备小节
```

`build/` 已被 `.gitignore` 忽略，属于生成产物，不提交。

## 8. CI

CI 模板保存在 `docs/ci/validate.yml.example`。把它复制到 `.github/workflows/validate.yml` 后，会在 push / pull request 时运行：

1. `python scripts/check_content.py`
2. `python scripts/build_book.py`

（首次推送时若使用的 GitHub token 没有 `workflow` 权限，无法直接提交 `.github/workflows/` 下的文件，可稍后在网页端添加或换用有 `workflow` scope 的 token。）

确保新增章节或翻译不会破坏目录结构。
