/* Interactive map of the five Blue Zones / longevity villages. */
(function () {
  "use strict";

  const mapEl = document.getElementById("zone-map");
  const panelEl = document.getElementById("zone-panel");
  const chipsEl = document.getElementById("zone-chips");
  const hintEl = document.getElementById("zone-hint");
  const tooltipEl = document.getElementById("zone-tooltip");
  if (!mapEl || !panelEl) return;

  let zones = [];
  let world = null;
  let selectedId = null;
  let view = "globe";
  let globeRotation = [-110, -10, 0];

  const SPHERE = { type: "Sphere" };

  Promise.all([
    fetch("data/bluezones.json").then(function (r) { return r.json(); }),
    fetch("vendor/countries-110m.json").then(function (r) { return r.json(); })
  ]).then(function (results) {
    const data = results[0];
    const topo = results[1];
    zones = data.zones || [];
    world = topojson.feature(topo, topo.objects.countries);

    buildChips();
    initViewToggle();

    const params = new URLSearchParams(window.location.search);
    const q = params.get("zone");
    selectedId = (q && zones.some(function (z) { return z.id === q; })) ? q : (zones[0] && zones[0].id);
    if (params.get("view") === "map") view = "map";
    Array.prototype.forEach.call(document.querySelectorAll(".view-toggle button"), function (b) {
      b.classList.toggle("active", b.dataset.view === view);
    });
    const sel = getSelected();
    if (sel) globeRotation = [-sel.coords[0], -sel.coords[1], 0];
    selectZone(selectedId, false);
    render();
  }).catch(function (err) {
    mapEl.innerHTML = '<div class="loading-error">长寿村数据加载失败。请通过本地服务器打开本页，例如在仓库根目录运行 <code>python -m http.server 8000 --directory website</code>。<br><small>' + err.message + "</small></div>";
  });

  function getSelected() {
    return zones.find(function (z) { return z.id === selectedId; });
  }

  function buildChips() {
    if (!chipsEl) return;
    chipsEl.innerHTML = "";
    zones.forEach(function (z) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip";
      btn.dataset.id = z.id;
      btn.innerHTML = '<span class="dot" style="background:' + z.color + '"></span>' + z.name;
      btn.addEventListener("click", function () { selectZone(z.id, true); });
      chipsEl.appendChild(btn);
    });
  }

  function updateChips() {
    if (!chipsEl) return;
    Array.prototype.forEach.call(chipsEl.querySelectorAll(".chip"), function (b) {
      b.classList.toggle("active", b.dataset.id === selectedId);
    });
  }

  function initViewToggle() {
    Array.prototype.forEach.call(document.querySelectorAll(".view-toggle button"), function (btn) {
      btn.addEventListener("click", function () {
        view = btn.dataset.view;
        Array.prototype.forEach.call(document.querySelectorAll(".view-toggle button"), function (b) {
          b.classList.toggle("active", b === btn);
        });
        const sel = getSelected();
        if (view === "globe" && sel) globeRotation = [-sel.coords[0], -sel.coords[1], 0];
        render();
      });
    });
  }

  function selectZone(id, center) {
    const z = zones.find(function (x) { return x.id === id; });
    if (!z) return;
    selectedId = id;
    updateChips();
    renderPanel(z);
    if (center && view === "globe") {
      globeRotation = [-z.coords[0], -z.coords[1], 0];
      render();
      return;
    }
    d3.selectAll("#zone-map .marker").classed("selected", function (d) { return d && d.id === selectedId; });
  }

  function renderPanel(z) {
    const traits = (z.traits || []).map(function (t) { return '<span class="tag">' + t + "</span>"; }).join("");
    const learn = (z.learn || []).map(function (t) { return "<li>" + t + "</li>"; }).join("");
    const chapters = (z.chapters || []).map(function (c) {
      return '<a href="' + c.path + '">' + c.label + "</a>";
    }).join("、");
    panelEl.innerHTML =
      '<div class="panel-head"><div><h2>' + z.name + '</h2><p class="sub">' + z.name_en + " · " + z.country + "</p></div>"
      + '<span class="climate-pill" style="background:' + z.color + '1f;color:' + z.color + '">蓝区 / 长寿村</span></div>'
      + '<p class="summary">' + z.tagline + "</p>"
      + '<p class="summary">' + z.description + "</p>"
      + '<div class="tags">' + traits + "</div>"
      + '<div class="related-wrap"><div class="concept-meta-label">值得借鉴</div><ul>' + learn + "</ul></div>"
      + '<div class="region-note"><strong>不要误读：</strong>' + z.caveat + "</div>"
      + '<div class="concept-meta"><span class="concept-meta-label">相关章节：</span>' + chapters + "</div>"
      + '<a class="region-link" href="read/appendices/E-a-week-of-self-discipline.html">把长寿村经验变成你的一周安排 → 附录 E</a>';
  }

  function showTooltip(event, d) {
    if (!tooltipEl) return;
    tooltipEl.innerHTML = "<strong>" + d.name + "</strong><span>" + d.country + " · " + d.tagline + "</span>";
    tooltipEl.style.display = "block";
    moveTooltip(event);
  }
  function moveTooltip(event) {
    if (!tooltipEl) return;
    const pt = d3.pointer(event, mapEl);
    tooltipEl.style.left = (pt[0] + 16) + "px";
    tooltipEl.style.top = (pt[1] + 12) + "px";
  }
  function hideTooltip() { if (tooltipEl) tooltipEl.style.display = "none"; }

  function addMarkers(parent, projection, isGlobe) {
    const groups = parent.selectAll("g.marker")
      .data(zones)
      .enter()
      .append("g")
      .attr("class", function (d) { return "marker" + (d.id === selectedId ? " selected" : ""); })
      .attr("role", "button")
      .attr("tabindex", 0)
      .attr("aria-label", function (d) { return d.name + "：查看长寿村介绍"; });

    groups
      .on("click", function (event, d) { event.stopPropagation(); selectZone(d.id, false); })
      .on("mouseenter", showTooltip)
      .on("mousemove", moveTooltip)
      .on("mouseleave", hideTooltip)
      .on("keydown", function (event, d) {
        if (event.key === "Enter" || event.key === " ") { event.preventDefault(); selectZone(d.id, false); }
      });

    groups.append("circle").attr("class", "marker-halo").attr("r", 11)
      .attr("fill", function (d) { return d.color; }).attr("opacity", 0.18);
    groups.append("circle").attr("class", "marker-dot").attr("r", 5.5)
      .attr("fill", function (d) { return d.color; }).attr("stroke", "#fff").attr("stroke-width", 2);
    groups.append("text").attr("class", "marker-label").attr("dy", -12).attr("text-anchor", "middle")
      .text(function (d) { return d.name; });

    function place() {
      groups.each(function (d) {
        const p = projection(d.coords);
        const visible = !isGlobe || globeVisible(projection, d.coords);
        const g = d3.select(this);
        g.style("display", visible ? null : "none");
        if (visible) g.attr("transform", "translate(" + p[0] + "," + p[1] + ")");
      });
    }
    place();
    return { place: place };
  }

  function globeVisible(projection, coords) {
    const r = projection.rotate();
    return d3.geoDistance(coords, [-r[0], -r[1]]) < Math.PI / 2 - 0.02;
  }

  function render() {
    d3.select(mapEl).selectAll("svg").remove();
    hideTooltip();
    const rect = mapEl.getBoundingClientRect();
    const W = Math.max(320, Math.round(rect.width || 760));
    const H = Math.max(320, Math.round(rect.height || 560));
    const svg = d3.select(mapEl).append("svg")
      .attr("viewBox", "0 0 " + W + " " + H)
      .attr("role", "img")
      .attr("aria-label", "长寿村地图");
    mapEl.classList.toggle("flat", view === "map");
    if (hintEl) {
      hintEl.textContent = view === "globe"
        ? "拖动旋转地球 · 点击标记查看长寿村"
        : "拖动或滚轮缩放 · 点击标记查看长寿村";
    }
    if (view === "globe") renderGlobe(svg, W, H);
    else renderFlatMap(svg, W, H);
  }

  function renderGlobe(svg, W, H) {
    const R = Math.min(W, H) * 0.42;
    const projection = d3.geoOrthographic().scale(R).translate([W / 2, H / 2]).rotate(globeRotation).clipAngle(90);
    const path = d3.geoPath(projection);
    svg.append("circle").attr("cx", W / 2).attr("cy", H / 2).attr("r", R + 16).attr("fill", "rgba(255,255,255,0.36)");
    const globeG = svg.append("g");
    globeG.append("circle").attr("class", "sphere").attr("cx", W / 2).attr("cy", H / 2).attr("r", R);
    const countriesG = globeG.append("g");
    countriesG.selectAll("path").data(world.features).enter().append("path").attr("class", "country").attr("d", path);
    globeG.append("path").datum(d3.geoGraticule10()).attr("class", "graticule").attr("d", path);
    const markers = addMarkers(globeG.append("g"), projection, true);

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
          const next = [r[0] + event.dx * 0.30, Math.max(-85, Math.min(85, r[1] - event.dy * 0.30)), 0];
          globeRotation = next;
          projection.rotate(next);
          update();
        })
        .on("end", function () { svg.style("cursor", "grab"); })
    );
  }

  function renderFlatMap(svg, W, H) {
    const margin = 18;
    const projection = d3.geoNaturalEarth1().fitExtent([[margin, margin], [W - margin, H - margin]], SPHERE);
    const path = d3.geoPath(projection);
    const root = svg.append("g");
    root.append("path").datum(SPHERE).attr("class", "ocean").attr("d", path);
    root.append("path").datum(d3.geoGraticule10()).attr("class", "graticule").attr("d", path);
    root.selectAll("path.country").data(world.features).enter().append("path").attr("class", "country").attr("d", path);
    addMarkers(root.append("g"), projection, false);
    svg.call(d3.zoom().scaleExtent([1, 6]).translateExtent([[0, 0], [W, H]])
      .on("zoom", function (event) { root.attr("transform", event.transform); }));
  }

  let rt = null;
  window.addEventListener("resize", function () {
    clearTimeout(rt);
    rt = setTimeout(function () { if (zones.length) render(); }, 180);
  });
})();
