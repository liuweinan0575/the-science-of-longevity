/* Interactive world map / globe for the regional advice data. */
(function () {
  "use strict";

  const CLIMATE_COLORS = {
    "humid-subtropical": "#2f7d5b",
    "mediterranean": "#c0843c",
    "tropical": "#2a8b98",
    "arid": "#b65f2e",
    "boreal": "#4d6fa8",
    "temperate-oceanic": "#668a4e",
    "continental": "#7a6aa2",
    "highland": "#8e5ca3"
  };

  const CLIMATE_LABELS = {
    "humid-subtropical": "亚热带湿润",
    "mediterranean": "地中海",
    "tropical": "热带",
    "arid": "干旱 / 沙漠",
    "boreal": "寒温带 / 亚寒带",
    "temperate-oceanic": "温带海洋性",
    "continental": "温带大陆性",
    "highland": "高原"
  };

  const mapEl = document.getElementById("map");
  const panelEl = document.getElementById("region-panel");
  const chipsEl = document.getElementById("region-chips");
  const legendEl = document.getElementById("legend");
  const hintEl = document.getElementById("map-hint");
  const tooltipEl = document.getElementById("map-tooltip");

  if (!mapEl || !panelEl) return;

  let regions = [];
  let world = null;
  let selectedId = null;
  let view = "globe";
  let globeRotation = [-115, -12, 0];
  let globeProjection = null;
  let globeMarkersUpdate = null;

  const SPHERE = { type: "Sphere" };

  Promise.all([
    fetch("data/regions.json").then(function (r) { return r.json(); }),
    fetch("vendor/countries-110m.json").then(function (r) { return r.json(); })
  ]).then(function (results) {
    const data = results[0];
    const topo = results[1];
    regions = data.regions.map(function (r) {
      return Object.assign({}, r, { color: CLIMATE_COLORS[r.climate_key] || "#2f7d5b" });
    });
    world = topojson.feature(topo, topo.objects.countries);

    buildLegend();
    buildChips();

    selectedId = data.meta && data.meta.default_region ? data.meta.default_region : (regions[0] && regions[0].id);
    const params = new URLSearchParams(window.location.search);
    const qRegion = params.get("region");
    if (qRegion && regions.some(function (r) { return r.id === qRegion; })) {
      selectedId = qRegion;
    }
    const qView = params.get("view");
    if (qView === "map" || qView === "globe") view = qView;
    initViewToggle();
    const selected = getSelected();
    if (selected) {
      globeRotation = [-selected.coords[0], -selected.coords[1], 0];
    }
    selectRegion(selectedId, { center: false, rerender: false });
    render();
  }).catch(function (err) {
    mapEl.innerHTML = '<div class="loading-error">地图数据加载失败。请通过本地服务器打开本页，例如在仓库根目录运行 <code>python -m http.server 8000 --directory website</code>。<br><small>' + err.message + "</small></div>";
  });

  function getSelected() {
    return regions.find(function (r) { return r.id === selectedId; });
  }

  function buildLegend() {
    if (!legendEl) return;
    const present = [];
    regions.forEach(function (r) {
      if (present.indexOf(r.climate_key) === -1) present.push(r.climate_key);
    });
    legendEl.innerHTML = present.map(function (key) {
      return '<span class="legend-item"><span class="dot" style="background:' + (CLIMATE_COLORS[key] || "#2f7d5b") + '"></span>' + (CLIMATE_LABELS[key] || key) + "</span>";
    }).join("");
  }

  function buildChips() {
    if (!chipsEl) return;
    chipsEl.innerHTML = "";
    regions.forEach(function (r) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip";
      btn.dataset.id = r.id;
      btn.innerHTML = '<span class="dot" style="background:' + r.color + '"></span>' + r.name;
      btn.addEventListener("click", function () {
        selectRegion(r.id, { center: true });
      });
      chipsEl.appendChild(btn);
    });
  }

  function updateChips() {
    if (!chipsEl) return;
    Array.prototype.forEach.call(chipsEl.querySelectorAll(".chip"), function (btn) {
      btn.classList.toggle("active", btn.dataset.id === selectedId);
    });
  }

  function initViewToggle() {
    Array.prototype.forEach.call(document.querySelectorAll(".view-toggle button"), function (btn) {
      btn.classList.toggle("active", btn.dataset.view === view);
      btn.addEventListener("click", function () {
        view = btn.dataset.view;
        Array.prototype.forEach.call(document.querySelectorAll(".view-toggle button"), function (b) {
          b.classList.toggle("active", b === btn);
        });
        const sel = getSelected();
        if (view === "globe" && sel) {
          globeRotation = [-sel.coords[0], -sel.coords[1], 0];
        }
        render();
      });
    });
  }

  function selectRegion(id, opts) {
    opts = opts || {};
    selectedId = id;
    const region = getSelected();
    if (!region) return;
    updateChips();
    renderPanel(region);
    if (opts.center && view === "globe") {
      globeRotation = [-region.coords[0], -region.coords[1], 0];
      render();
      return;
    }
    if (opts.rerender) {
      render();
      return;
    }
    d3.selectAll("#map .marker").classed("selected", function (d) { return d && d.id === selectedId; });
  }

  function renderPanel(r) {
    const seasons = r.seasons.map(function (s) {
      return '<div class="season"><h3>' + s.label + '</h3><dl>'
        + '<dt>运动</dt><dd>' + s.activity + '</dd>'
        + '<dt>饮食</dt><dd>' + s.diet + '</dd>'
        + '<dt>断食/补水</dt><dd>' + s.fasting + '</dd>'
        + '</dl></div>';
    }).join("");
    const tags = r.tags.map(function (t) { return '<span class="tag">' + t + "</span>"; }).join("");
    const link = r.id === "hangzhou"
      ? '<a class="region-link" href="../content/zh-CN/appendices/E-a-week-of-self-discipline.md" target="_blank" rel="noopener">查看附录 E「自律的一周」全文 →</a>'
      : "";
    panelEl.innerHTML =
      '<div class="panel-head"><div><h2>' + r.name + '</h2><p class="sub">' + r.name_en + " · " + r.country + '</p></div>'
      + '<span class="climate-pill" style="background:' + hexToSoft(r.color) + ';color:' + r.color + '">' + r.climate + "</span></div>"
      + '<p class="summary">' + r.summary + "</p>"
      + '<div class="tags">' + tags + "</div>"
      + seasons
      + '<div class="region-note"><strong>本地提醒：</strong>' + r.note + "</div>"
      + '<p class="region-source">来源：' + r.source + "</p>"
      + link;
  }

  function hexToSoft(hex) {
    return hex + "1f";
  }

  function tooltipShow(event, d) {
    if (!tooltipEl) return;
    tooltipEl.innerHTML = "<strong>" + d.name + "</strong><span>" + d.country + " · " + d.climate + "</span>";
    tooltipEl.style.display = "block";
    tooltipMove(event);
  }
  function tooltipMove(event) {
    if (!tooltipEl) return;
    const pt = d3.pointer(event, mapEl);
    tooltipEl.style.left = (pt[0] + 16) + "px";
    tooltipEl.style.top = (pt[1] + 12) + "px";
  }
  function tooltipHide() {
    if (tooltipEl) tooltipEl.style.display = "none";
  }

  function bindMarker(g) {
    g.on("click", function (event, d) {
        event.stopPropagation();
        selectRegion(d.id, { center: false });
      })
      .on("mouseenter", tooltipShow)
      .on("mousemove", tooltipMove)
      .on("mouseleave", tooltipHide)
      .on("keydown", function (event, d) {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          selectRegion(d.id, { center: false });
        }
      });
  }

  function addMarkers(parent, projection, isGlobe) {
    const markerGroups = parent.selectAll("g.marker")
      .data(regions)
      .enter()
      .append("g")
      .attr("class", function (d) {
        return "marker" + (d.id === selectedId ? " selected" : "");
      })
      .attr("role", "button")
      .attr("tabindex", 0)
      .attr("aria-label", function (d) { return d.name + "：查看地区建议"; });

    bindMarker(markerGroups);
    markerGroups.append("circle")
      .attr("class", "marker-halo")
      .attr("r", 11)
      .attr("fill", function (d) { return d.color; })
      .attr("opacity", 0.18);
    markerGroups.append("circle")
      .attr("class", "marker-dot")
      .attr("r", 5.5)
      .attr("fill", function (d) { return d.color; })
      .attr("stroke", "#fff")
      .attr("stroke-width", 2);
    markerGroups.append("text")
      .attr("class", "marker-label")
      .attr("dy", -12)
      .attr("text-anchor", "middle")
      .text(function (d) { return d.name; });

    function place() {
      markerGroups.each(function (d) {
        const p = projection(d.coords);
        const visible = !isGlobe || globeVisible(projection, d.coords);
        const g = d3.select(this);
        g.style("display", visible ? null : "none");
        if (visible) g.attr("transform", "translate(" + p[0] + "," + p[1] + ")");
      });
    }
    place();
    return { groups: markerGroups, place: place };
  }

  function globeVisible(projection, coords) {
    const r = projection.rotate();
    const center = [-r[0], -r[1]];
    return d3.geoDistance(coords, center) < Math.PI / 2 - 0.02;
  }

  function render() {
    const svgOld = d3.select(mapEl).selectAll("svg");
    svgOld.remove();
    tooltipHide();

    const rect = mapEl.getBoundingClientRect();
    const W = Math.max(320, Math.round(rect.width || 760));
    const H = Math.max(320, Math.round(rect.height || 560));

    const svg = d3.select(mapEl)
      .append("svg")
      .attr("viewBox", "0 0 " + W + " " + H)
      .attr("role", "img")
      .attr("aria-label", "世界长寿地图");

    mapEl.classList.toggle("flat", view === "map");
    if (hintEl) {
      hintEl.textContent = view === "globe"
        ? "拖动旋转地球 · 点击标记查看建议"
        : "拖动或滚轮缩放 · 点击标记查看建议";
    }

    if (view === "globe") renderGlobe(svg, W, H);
    else renderFlatMap(svg, W, H);
  }

  function renderGlobe(svg, W, H) {
    const R = Math.min(W, H) * 0.42;
    const projection = d3.geoOrthographic()
      .scale(R)
      .translate([W / 2, H / 2])
      .rotate(globeRotation)
      .clipAngle(90);
    globeProjection = projection;
    const path = d3.geoPath(projection);

    svg.append("circle")
      .attr("cx", W / 2)
      .attr("cy", H / 2)
      .attr("r", R + 16)
      .attr("fill", "rgba(255,255,255,0.36)");

    const globeG = svg.append("g").attr("class", "globe-group");
    globeG.append("circle")
      .attr("class", "sphere")
      .attr("cx", W / 2)
      .attr("cy", H / 2)
      .attr("r", R);

    const countriesG = globeG.append("g").attr("class", "countries");
    countriesG.selectAll("path")
      .data(world.features)
      .enter()
      .append("path")
      .attr("class", "country")
      .attr("d", path);

    globeG.append("path")
      .datum(d3.geoGraticule10())
      .attr("class", "graticule")
      .attr("d", path);

    const markersG = globeG.append("g").attr("class", "markers");
    const markers = addMarkers(markersG, projection, true);

    function update() {
      countriesG.selectAll("path").attr("d", path);
      globeG.select("path.graticule").attr("d", path);
      markers.place();
    }

    svg.style("cursor", "grab").call(
      d3.drag()
        .on("start", function () { svg.style("cursor", "grabbing"); })
        .on("drag", function (event) {
          const r = projection.rotate();
          const k = 0.30;
          const next = [
            r[0] + event.dx * k,
            Math.max(-85, Math.min(85, r[1] - event.dy * k)),
            0
          ];
          globeRotation = next;
          projection.rotate(next);
          update();
        })
        .on("end", function () { svg.style("cursor", "grab"); })
    );
  }

  function renderFlatMap(svg, W, H) {
    const margin = 18;
    const projection = d3.geoNaturalEarth1()
      .fitExtent([[margin, margin], [W - margin, H - margin]], SPHERE);
    const path = d3.geoPath(projection);

    const root = svg.append("g");
    root.append("path")
      .datum(SPHERE)
      .attr("class", "ocean")
      .attr("d", path);
    root.append("path")
      .datum(d3.geoGraticule10())
      .attr("class", "graticule")
      .attr("d", path);
    root.selectAll("path.country")
      .data(world.features)
      .enter()
      .append("path")
      .attr("class", "country")
      .attr("d", path);

    const markersG = root.append("g").attr("class", "markers");
    addMarkers(markersG, projection, false);

    const zoom = d3.zoom()
      .scaleExtent([1, 6])
      .translateExtent([[0, 0], [W, H]])
      .on("zoom", function (event) {
        root.attr("transform", event.transform);
      });
    svg.call(zoom);
  }

  // Re-render on resize (debounced).
  let resizeTimer = null;
  window.addEventListener("resize", function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () {
      if (regions.length) render();
    }, 180);
  });
})();
