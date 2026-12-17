/* Knowledge graph: concepts linked by relations, click to view papers by year. */
(function () {
  "use strict";

  const graphEl = document.getElementById("graph");
  const panelEl = document.getElementById("concept-panel");
  const filterEl = document.getElementById("category-filter");
  const legendEl = document.getElementById("graph-legend");
  const searchEl = document.getElementById("concept-search");
  const resetEl = document.getElementById("graph-reset");
  const hintEl = document.getElementById("graph-hint");
  const tooltipEl = document.getElementById("graph-tooltip");

  if (!graphEl || !panelEl) return;

  let data = null;
  let concepts = [];
  let graphConcepts = [];
  let paperById = {};
  let conceptById = {};
  let categoryById = {};
  let categoryColors = {};
  let activeCategory = "all";
  let query = "";
  let selectedId = null;
  let currentSim = null;
  let currentZoom = null;
  let currentSvg = null;

  fetch("data/knowledge.json")
    .then(function (r) { return r.json(); })
    .then(function (json) {
      data = json;
      concepts = json.concepts || [];
      graphConcepts = concepts.filter(function (c) { return c.graph !== false; });
      concepts.forEach(function (c) { conceptById[c.id] = c; });
      (json.papers || []).forEach(function (p) { paperById[p.id] = p; });
      (json.categories || []).forEach(function (c) {
        categoryById[c.id] = c;
        categoryColors[c.id] = c.color || "#2f7d5b";
      });

      buildFilters();
      buildLegend();

      const hash = (window.location.hash || "").replace(/^#/, "");
      if (hash && conceptById[hash]) selectedId = hash;
      else if (json.meta && json.meta.default_concept && conceptById[json.meta.default_concept]) selectedId = json.meta.default_concept;
      else if (graphConcepts[0]) selectedId = graphConcepts[0].id;

      renderGraph();
      selectConcept(selectedId, false);
      bindEvents();
    })
    .catch(function (err) {
      graphEl.innerHTML = '<div class="loading-error">知识图谱数据加载失败。请通过本地服务器打开本页，例如在仓库根目录运行 <code>python -m http.server 8000 --directory website</code>。<br><small>' + escapeHtml(err.message) + "</small></div>";
    });

  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function buildFilters() {
    if (!filterEl) return;
    const items = [{ id: "all", label: "全部" }].concat(data.categories || []);
    filterEl.innerHTML = items.map(function (c) {
      const active = c.id === activeCategory ? " active" : "";
      const dot = c.id === "all" ? "" : '<span class="dot" style="background:' + (c.color || "#2f7d5b") + '"></span>';
      return '<button type="button" class="chip filter-chip' + active + '" data-cat="' + c.id + '">' + dot + escapeHtml(c.label) + "</button>";
    }).join("");
    Array.prototype.forEach.call(filterEl.querySelectorAll("button"), function (btn) {
      btn.addEventListener("click", function () {
        activeCategory = btn.dataset.cat;
        Array.prototype.forEach.call(filterEl.querySelectorAll("button"), function (b) {
          b.classList.toggle("active", b === btn);
        });
        renderGraph();
      });
    });
  }

  function buildLegend() {
    if (!legendEl) return;
    legendEl.innerHTML = (data.categories || []).map(function (c) {
      return '<span class="legend-item"><span class="dot" style="background:' + (c.color || "#2f7d5b") + '"></span>' + escapeHtml(c.label) + "</span>";
    }).join("");
  }

  function bindEvents() {
    if (searchEl) {
      searchEl.addEventListener("input", function () {
        query = searchEl.value.trim().toLowerCase();
        renderGraph();
      });
    }
    if (resetEl) {
      resetEl.addEventListener("click", function () {
        renderGraph();
      });
    }
    window.addEventListener("hashchange", function () {
      const h = (window.location.hash || "").replace(/^#/, "");
      if (h && conceptById[h] && h !== selectedId) selectConcept(h, false);
    });
    let rt = null;
    window.addEventListener("resize", function () {
      clearTimeout(rt);
      rt = setTimeout(function () { if (data) renderGraph(); }, 200);
    });
  }

  function filteredNodes() {
    return graphConcepts.filter(function (c) {
      if (activeCategory !== "all" && c.category !== activeCategory) return false;
      if (query) {
        const hay = (c.name + " " + (c.en || "") + " " + c.id).toLowerCase();
        if (hay.indexOf(query) === -1) return false;
      }
      return true;
    });
  }

  function buildLinks(nodes) {
    const ids = {};
    nodes.forEach(function (n) { ids[n.id] = true; });
    const seen = {};
    const links = [];
    nodes.forEach(function (n) {
      (n.related || []).forEach(function (r) {
        if (!ids[r]) return;
        const key = n.id < r ? n.id + "|" + r : r + "|" + n.id;
        if (seen[key]) return;
        seen[key] = true;
        links.push({ source: n.id, target: r });
      });
    });
    return links;
  }

  function nodeRadius(d) {
    const n = (d.papers || []).length;
    return 6 + Math.min(9, Math.sqrt(n) * 2.3);
  }

  function renderGraph() {
    if (!data) return;
    if (currentSim) currentSim.stop();
    d3.select(graphEl).selectAll("svg").remove();
    hideTooltip();

    const rect = graphEl.getBoundingClientRect();
    const W = Math.max(320, Math.round(rect.width || 760));
    const H = Math.max(360, Math.round(rect.height || 600));

    const svg = d3.select(graphEl)
      .append("svg")
      .attr("viewBox", "0 0 " + W + " " + H)
      .attr("role", "img")
      .attr("aria-label", "概念知识图谱");
    currentSvg = svg;

    const root = svg.append("g");

    const zoom = d3.zoom()
      .scaleExtent([0.45, 3.5])
      .on("zoom", function (event) { root.attr("transform", event.transform); });
    currentZoom = zoom;
    svg.call(zoom);
    svg.on("dblclick.zoom", null);

    const nodes = filteredNodes().map(function (c) { return Object.assign({}, c); });
    const links = buildLinks(nodes);

    if (hintEl) {
      hintEl.textContent = activeCategory === "all" && !query
        ? "拖动节点 · 滚轮缩放 · 点击概念查看论文"
        : "显示 " + nodes.length + " 个概念 · 拖动/缩放 · 点击查看论文";
    }

    if (!nodes.length) {
      svg.append("text")
        .attr("x", W / 2).attr("y", H / 2)
        .attr("text-anchor", "middle")
        .attr("fill", "#5f6e64")
        .attr("font-size", 14)
        .text("没有匹配的概念，试试其他关键词或类别。");
      return;
    }

    const linkSel = root.append("g")
      .attr("class", "glinks")
      .selectAll("line")
      .data(links)
      .enter()
      .append("line")
      .attr("class", "glink");

    const nodeSel = root.append("g")
      .attr("class", "gnodes")
      .selectAll("g")
      .data(nodes)
      .enter()
      .append("g")
      .attr("class", function (d) {
        return "gnode" + (d.id === selectedId ? " selected" : "");
      })
      .attr("tabindex", 0)
      .attr("role", "button")
      .attr("aria-label", function (d) { return d.name + "：查看概念解释与相关论文"; });

    nodeSel.append("circle")
      .attr("class", "gnode-halo")
      .attr("r", function (d) { return nodeRadius(d) + 6; })
      .attr("fill", function (d) { return categoryColors[d.category] || "#2f7d5b"; })
      .attr("opacity", 0.14);

    nodeSel.append("circle")
      .attr("class", "gnode-dot")
      .attr("r", nodeRadius)
      .attr("fill", function (d) { return categoryColors[d.category] || "#2f7d5b"; })
      .attr("stroke", "#fff")
      .attr("stroke-width", 2);

    nodeSel.append("text")
      .attr("class", "gnode-label")
      .attr("text-anchor", "middle")
      .attr("dy", function (d) { return nodeRadius(d) + 14; })
      .text(function (d) { return d.name; });

    nodeSel
      .on("click", function (event, d) {
        event.stopPropagation();
        selectConcept(d.id);
      })
      .on("keydown", function (event, d) {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          selectConcept(d.id);
        }
      })
      .on("mouseenter", function (event, d) { showTooltip(event, d); })
      .on("mousemove", function (event) { moveTooltip(event); })
      .on("mouseleave", hideTooltip);

    const sim = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(links).id(function (d) { return d.id; }).distance(78).strength(0.32))
      .force("charge", d3.forceManyBody().strength(-230))
      .force("center", d3.forceCenter(W / 2, H / 2))
      .force("collide", d3.forceCollide().radius(function (d) { return nodeRadius(d) + 17; }))
      .force("x", d3.forceX(W / 2).strength(0.035))
      .force("y", d3.forceY(H / 2).strength(0.035))
      .on("tick", function () {
        linkSel
          .attr("x1", function (d) { return d.source.x; })
          .attr("y1", function (d) { return d.source.y; })
          .attr("x2", function (d) { return d.target.x; })
          .attr("y2", function (d) { return d.target.y; });
        nodeSel.attr("transform", function (d) { return "translate(" + d.x + "," + d.y + ")"; });
      });

    nodeSel.call(
      d3.drag()
        .on("start", function (event, d) {
          if (!event.active) sim.alphaTarget(0.25).restart();
          d.fx = d.x; d.fy = d.y;
        })
        .on("drag", function (event, d) {
          d.fx = event.x; d.fy = event.y;
        })
        .on("end", function (event, d) {
          if (!event.active) sim.alphaTarget(0);
          d.fx = null; d.fy = null;
        })
    );

    currentSim = sim;
    // Apply selection after DOM creation.
    if (selectedId) {
      nodeSel.classed("selected", function (d) { return d.id === selectedId; });
    }
  }

  function showTooltip(event, d) {
    if (!tooltipEl) return;
    tooltipEl.innerHTML = "<strong>" + escapeHtml(d.name) + "</strong><span>" + escapeHtml(d.en) + " · " + (d.papers || []).length + " 篇论文</span>";
    tooltipEl.style.display = "block";
    moveTooltip(event);
  }
  function moveTooltip(event) {
    if (!tooltipEl) return;
    const pt = d3.pointer(event, graphEl);
    tooltipEl.style.left = (pt[0] + 16) + "px";
    tooltipEl.style.top = (pt[1] + 12) + "px";
  }
  function hideTooltip() {
    if (tooltipEl) tooltipEl.style.display = "none";
  }

  function selectConcept(id, updateHash) {
    if (updateHash === undefined) updateHash = true;
    const c = conceptById[id];
    if (!c) return;
    selectedId = id;
    if (updateHash) history.replaceState(null, "", "#" + id);
    renderPanel(c);
    d3.selectAll(".gnode").classed("selected", function (d) { return d.id === id; });
  }

  function renderPanel(c) {
    const cat = categoryById[c.category] || { label: c.category, color: "#2f7d5b" };
    const color = cat.color || "#2f7d5b";
    const chapterLinks = (c.chapter_links || []).map(function (ch) {
      return '<a href="' + escapeHtml(ch.path) + '">' + escapeHtml(ch.label) + "</a>";
    }).join("、");
    const related = (c.related || []).map(function (rid) {
      const r = conceptById[rid];
      if (!r) return "";
      const rc = (categoryById[r.category] || {}).color || "#2f7d5b";
      return '<button type="button" class="chip related-chip" data-id="' + escapeHtml(rid) + '"><span class="dot" style="background:' + rc + '"></span>' + escapeHtml(r.name) + "</button>";
    }).join("");

    const papers = (c.papers || []).map(function (pid) { return paperById[pid]; }).filter(Boolean);
    const groups = {};
    papers.forEach(function (p) { (groups[p.year] = groups[p.year] || []).push(p); });
    const years = Object.keys(groups).map(Number).sort(function (a, b) { return b - a; });
    let papersHtml = "";
    if (!years.length) {
      papersHtml = '<p class="muted">该概念暂无关联论文。</p>';
    } else {
      papersHtml = years.map(function (y, idx) {
        const items = groups[y].sort(function (a, b) { return a.title.localeCompare(b.title); });
        const itemsHtml = items.map(function (p) {
          const title = p.url
            ? '<a href="' + escapeHtml(p.url) + '" target="_blank" rel="noopener">' + escapeHtml(p.title) + "</a>"
            : escapeHtml(p.title);
          return '<li class="paper-item"><div class="paper-title">' + title + "</div>"
            + '<div class="paper-meta">' + escapeHtml(p.authors) + " · <em>" + escapeHtml(p.journal) + "</em>"
            + (p.details ? ", " + escapeHtml(p.details) : "") + "</div>"
            + (p.note ? '<p class="paper-note">' + escapeHtml(p.note) + "</p>" : "")
            + "</li>";
        }).join("");
        return '<details class="year-group"' + (idx === 0 ? " open" : "") + ">"
          + '<summary><span class="year-badge">' + y + '</span><span class="year-count">' + items.length + " 篇论文</span></summary>"
          + '<ul class="paper-list">' + itemsHtml + "</ul></details>";
      }).join("");
    }

    panelEl.innerHTML =
      '<div class="panel-head"><div><h2>' + escapeHtml(c.name) + '</h2><p class="sub">' + escapeHtml(c.en) + "</p></div>"
      + '<span class="climate-pill" style="background:' + color + '1f;color:' + color + '">' + escapeHtml(cat.label) + "</span></div>"
      + '<p class="summary">' + escapeHtml(c.definition) + "</p>"
      + (chapterLinks ? '<div class="concept-meta"><span class="concept-meta-label">相关章节：</span>' + chapterLinks + "</div>" : "")
      + (related ? '<div class="related-wrap"><div class="concept-meta-label">相关概念</div><div class="related-chips">' + related + "</div></div>" : "")
      + '<div class="papers-header"><h3>相关研究论文</h3><span>共 ' + papers.length + " 篇 · 按年份展开</span></div>"
      + papersHtml
      + '<a class="region-link" href="read/appendices/G-glossary.html#term-' + escapeHtml(c.id) + '" target="_blank" rel="noopener">查看附录 G 词条 →</a>';

    Array.prototype.forEach.call(panelEl.querySelectorAll(".related-chip"), function (btn) {
      btn.addEventListener("click", function () {
        selectConcept(btn.dataset.id);
      });
    });
  }
})();
