/* "一生：从细胞到人" — animated life stages + stage snapshots + component timelines. */
(function () {
  "use strict";

  const tabsEl = document.getElementById("level-tabs");
  const introEl = document.getElementById("level-intro");
  const visualEl = document.getElementById("life-visual");
  const titleEl = document.getElementById("life-stage-title");
  const levelLabelEl = document.getElementById("life-level-label");
  const stageLabelEl = document.getElementById("life-stage-label");
  const summaryEl = document.getElementById("life-stage-summary");
  const progressBar = document.getElementById("life-progress-bar");
  const detailEl = document.getElementById("life-stage-detail");
  const stageCompsEl = document.getElementById("life-stage-components");
  const thumbsEl = document.getElementById("life-stage-thumbs");
  const compsEl = document.getElementById("life-components");
  const compDetailEl = document.getElementById("life-component-detail");
  const playBtn = document.getElementById("life-play");
  const restartBtn = document.getElementById("life-restart");

  if (!visualEl) return;

  const data = window.LIFE_DATA;
  if (!data || !data.levels || !data.levels.length) {
    visualEl.innerHTML = '<div class="loading-error">一生数据未加载。请确认页面已加载 data/life.js。</div>';
    return;
  }

  const LEVELS = data.levels;
  let levelIdx = 0;
  let stageIdx = 0;
  let compIdx = 0;
  const qp = new URLSearchParams(window.location.search);
  if (qp.get("level")) {
    const li = LEVELS.findIndex(function (l) { return l.id === qp.get("level"); });
    if (li >= 0) levelIdx = li;
  }
  if (qp.get("stage") !== null) {
    const si = parseInt(qp.get("stage"), 10);
    if (!isNaN(si)) stageIdx = Math.max(0, Math.min(LEVELS[levelIdx].stages.length - 1, si));
  }
  if (qp.get("component")) {
    const ci = LEVELS[levelIdx].components.findIndex(function (c) { return c.id === qp.get("component"); });
    if (ci >= 0) compIdx = ci;
  }
  let playing = false;
  let timer = null;
  const STAGE_MS = 2600;

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function currentLevel() { return LEVELS[levelIdx]; }

  function svgWrap(inner, mini) {
    return '<svg viewBox="0 0 420 300" role="img" aria-label="生命阶段示意图" class="' + (mini ? "life-mini-svg" : "life-main-svg") + '">' + inner + "</svg>";
  }

  /* ---------- SVG illustrations ---------- */

  function cellSvg(i) {
    const colors = ["#a9cfbd", "#86bfa5", "#69b092", "#d39b55", "#bfae95"];
    const r = [0.58, 0.82, 0.92, 1.02, 0.62][i];
    const cx = 210, cy = 155, rx = 88 * r, ry = 78 * r;
    const stroke = colors[i];
    let p = [];
    p.push('<circle cx="' + cx + '" cy="' + cy + '" r="' + (rx + 16) + '" fill="' + stroke + '" opacity="0.13"/>');
    if (i < 4) {
      p.push('<ellipse class="la-breathe" data-part="membrane" cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" fill="#eef7f1" stroke="' + stroke + '" stroke-width="3"/>');
      for (let k = 0; k < 8; k++) {
        const a = (Math.PI * 2 * k) / 8;
        const x1 = cx + Math.cos(a) * rx, y1 = cy + Math.sin(a) * ry;
        const x2 = cx + Math.cos(a) * (rx + 9), y2 = cy + Math.sin(a) * (ry + 9);
        p.push('<line data-part="membrane" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + stroke + '" stroke-width="2"/>');
        p.push('<circle data-part="membrane" cx="' + x2.toFixed(1) + '" cy="' + y2.toFixed(1) + '" r="2.6" fill="' + stroke + '"/>');
      }
      const nr = [20, 25, 28, 33][i];
      p.push('<g data-part="nucleus">');
      p.push('<circle cx="' + cx + '" cy="' + cy + '" r="' + nr + '" fill="#f6efdf" stroke="#a99b7d" stroke-width="2"/>');
      p.push('<circle cx="' + (cx - 5) + '" cy="' + (cy - 4) + '" r="' + (nr * 0.3).toFixed(1) + '" fill="#d9c8a8"/>');
      p.push('<path d="M' + (cx - nr - 8) + ' ' + (cy + 2) + ' L' + (cx - nr - 2) + ' ' + (cy + 2) + '" stroke="#b08045" stroke-width="3" stroke-linecap="round"/>');
      p.push('</g>');
      // ER & Golgi (new component)
      const erColor = i === 3 ? "#c9a06b" : "#9cb4a4";
      p.push('<g data-part="er-golgi" class="la-float" style="animation-delay:-0.9s">'
        + '<path d="M' + (cx - 48 * r) + ' ' + (cy + 26 * r) + ' Q ' + (cx - 26 * r) + ' ' + (cy + 40 * r) + ' ' + (cx - 4 * r) + ' ' + (cy + 26 * r) + '" fill="none" stroke="' + erColor + '" stroke-width="2.2" stroke-linecap="round"/>'
        + '<path d="M' + (cx - 43 * r) + ' ' + (cy + 37 * r) + ' Q ' + (cx - 22 * r) + ' ' + (cy + 50 * r) + ' ' + (cx + 2 * r) + ' ' + (cy + 36 * r) + '" fill="none" stroke="' + erColor + '" stroke-width="2" stroke-linecap="round"/>'
        + '</g>');
    } else {
      p.push('<circle data-part="membrane" cx="172" cy="140" r="28" fill="#e8e2d5" stroke="#b9ac96" stroke-width="2"/>');
      p.push('<circle data-part="membrane" cx="238" cy="165" r="21" fill="#e8e2d5" stroke="#b9ac96" stroke-width="2"/>');
      p.push('<circle data-part="membrane" cx="205" cy="200" r="14" fill="#e8e2d5" stroke="#b9ac96" stroke-width="2"/>');
      p.push('<circle class="la-pulse" cx="290" cy="150" r="26" fill="#d8ebe1" stroke="#7fae97" stroke-width="2"/>');
      p.push('<circle cx="290" cy="150" r="10" fill="#8fbfa7"/>');
    }
    const nMito = [2, 4, 5, 5, 2][i];
    const mPos = [[-46, -20], [42, -30], [46, 28], [-36, 34], [4, 40], [-12, -46], [30, 4], [-55, 8]];
    const mColor = i === 3 ? "#c97a3b" : "#7d9b86";
    for (let j = 0; j < nMito; j++) {
      const mx = cx + mPos[j][0] * r, my = cy + mPos[j][1] * r;
      const rot = (j * 37) % 60 - 30;
      p.push('<g class="la-float" data-part="mitochondria" style="animation-delay:-' + (j * 0.6).toFixed(1) + 's" transform="rotate(' + rot + ' ' + mx + ' ' + my + ')">'
        + '<ellipse cx="' + mx + '" cy="' + my + '" rx="12" ry="6" fill="' + mColor + '" opacity="' + (i === 4 ? 0.45 : 0.9) + '"/>'
        + '<path d="M' + (mx - 8) + ' ' + my + ' Q ' + (mx - 3) + ' ' + (my - 5) + ' ' + mx + ' ' + my + ' T ' + (mx + 8) + ' ' + my + '" fill="none" stroke="#fff" stroke-width="1.2" opacity="0.75"/>'
        + '</g>');
    }
    const nAuto = [1, 3, 3, 1, 0][i];
    const aPos = [[-28, 10], [22, -12], [-2, 28], [30, 20]];
    for (let j = 0; j < nAuto; j++) {
      const ax = cx + aPos[j][0] * r, ay = cy + aPos[j][1] * r;
      p.push('<circle data-part="autophagy" class="la-pulse" style="animation-delay:-' + (j * 0.7).toFixed(1) + 's" cx="' + ax + '" cy="' + ay + '" r="6" fill="none" stroke="#8b9f91" stroke-width="1.8" stroke-dasharray="3 2"/>');
    }
    if (i === 3) {
      const dots = [[-100, -48], [104, -42], [-108, 30], [100, 52], [58, -80], [-64, 78], [8, -100], [-16, 102]];
      dots.forEach(function (d, k) {
        p.push('<circle class="la-pulse" style="animation-delay:-' + (k * 0.3).toFixed(1) + 's" cx="' + (cx + d[0]) + '" cy="' + (cy + d[1]) + '" r="3.5" fill="#d08b45" opacity="0.75"/>');
      });
    }
    return svgWrap(p.join(""));
  }

  function tissueSvg(i) {
    const n = [9, 16, 12, 7][i];
    const col = ["#cbbd9c", "#b98d55", "#b09a79", "#9e9382"][i];
    const w = [1.4, 2.1, 1.6, 1.1][i];
    const amp = [5, 9, 5, 2][i];
    let p = [];
    p.push('<rect x="12" y="12" width="396" height="276" rx="18" fill="#fbf8f0" opacity="0.55"/>');
    for (let k = 0; k < n; k++) {
      const y = 34 + k * (232 / Math.max(1, n - 1));
      const d = "M20 " + y.toFixed(1) + " C 115 " + (y - amp).toFixed(1) + ", 200 " + (y + amp).toFixed(1) + ", 400 " + y.toFixed(1);
      p.push('<path class="la-float" data-part="collagen" style="animation-delay:-' + (k * 0.25).toFixed(1) + 's" d="' + d + '" fill="none" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round" opacity="' + (0.85 - k * 0.015).toFixed(2) + '"/>');
    }
    const nEl = [3, 6, 4, 2][i];
    for (let k = 0; k < nEl; k++) {
      const y = 50 + k * (195 / Math.max(1, nEl - 1));
      const d = "M26 " + y.toFixed(1) + " C 120 " + (y + 72 - amp).toFixed(1) + ", 260 " + (y - 70 + amp).toFixed(1) + ", 394 " + y.toFixed(1);
      p.push('<path class="la-float" data-part="elastin" style="animation-delay:-' + (k * 0.4 + 0.3).toFixed(1) + 's" d="' + d + '" fill="none" stroke="#86b4a5" stroke-width="1.3" stroke-linecap="round" opacity="' + (0.62 - k * 0.02).toFixed(2) + '"/>');
    }
    p.push('<path class="la-flow" data-part="capillaries" d="M30 240 C 110 190, 150 260, 230 220 S 330 170, 392 200" fill="none" stroke="#c76c61" stroke-width="' + (i === 3 ? 2 : 3) + '" stroke-linecap="round" opacity="' + (i === 3 ? 0.55 : 0.85) + '"/>');
    const cells = [[90, 78], [245, 64], [310, 120], [150, 150], [270, 188], [90, 196], [330, 236]];
    const count = [5, 7, 5, 3][i];
    for (let k = 0; k < count; k++) {
      const x = cells[k][0], y = cells[k][1], rot = (k * 41) % 60 - 30;
      p.push('<g class="la-float" data-part="fibroblasts" style="animation-delay:-' + (k * 0.5).toFixed(1) + 's" transform="rotate(' + rot + ' ' + x + ' ' + y + ')">'
        + '<ellipse cx="' + x + '" cy="' + y + '" rx="17" ry="7" fill="#8fb8a0" stroke="#5f8e75" stroke-width="1.5"/>'
        + '<circle cx="' + x + '" cy="' + y + '" r="4" fill="#f0e8d5" stroke="#5f8e75" stroke-width="1"/>'
        + '</g>');
    }
    const immune = [[130, 110], [290, 160], [70, 210], [335, 90], [210, 236]];
    const nImm = [2, 3, 3, 1][i];
    for (let k = 0; k < nImm; k++) {
      const x = immune[k][0], y = immune[k][1];
      p.push('<g class="la-pulse" data-part="immune" style="animation-delay:-' + (k * 0.5).toFixed(1) + 's">'
        + '<circle cx="' + x + '" cy="' + y + '" r="9" fill="#b7a8cc" opacity="0.85"/>'
        + '<circle cx="' + (x - 2) + '" cy="' + (y - 2) + '" r="3" fill="#6f5b95"/>'
        + '</g>');
    }
    const ecm = [[130, 100], [210, 90], [280, 110], [180, 200], [320, 180], [70, 150], [230, 250], [350, 80], [120, 240], [260, 130]];
    const nEcm = [4, 10, 6, 2][i];
    for (let k = 0; k < nEcm; k++) {
      p.push('<circle class="la-pulse" data-part="ecm" style="animation-delay:-' + (k * 0.4).toFixed(1) + 's" cx="' + ecm[k][0] + '" cy="' + ecm[k][1] + '" r="3.2" fill="#7fb2bf" opacity="0.6"/>');
    }
    return svgWrap(p.join(""));
  }

  function heartSvg(i) {
    const scales = [0.6, 0.85, 1, 1.05, 1.08];
    const colors = ["#e8a0a0", "#db7070", "#cd5555", "#b95c4c", "#9c6d60"];
    const cls = i >= 3 ? "la-beat-weak" : "la-beat";
    const heartPath = "M210 118 C 165 62, 88 88, 102 154 C 116 210, 184 240, 210 262 C 236 240, 304 210, 318 154 C 332 88, 255 62, 210 118 Z";
    let p = [];
    p.push('<g transform="translate(210 150) scale(' + scales[i] + ') translate(-210 -150)">');
    p.push('<path class="la-flow" data-part="coronary" d="M196 112 L180 48" stroke="#c98787" stroke-width="8" fill="none" stroke-linecap="round"/>');
    p.push('<path class="la-flow" data-part="coronary" d="M224 112 L242 54" stroke="#87a9c9" stroke-width="7" fill="none" stroke-linecap="round"/>');
    p.push('<path class="' + cls + '" data-part="cardiomyocytes" d="' + heartPath + '" fill="' + colors[i] + '" stroke="#fff" stroke-width="3"/>');
    p.push('<path data-part="coronary" d="M210 190 C 190 170, 175 150, 150 140" fill="none" stroke="#f3d7c7" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>');
    p.push('<path data-part="coronary" d="M212 190 C 235 175, 250 155, 275 145" fill="none" stroke="#f3d7c7" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>');
    p.push('<g data-part="valves">');
    p.push('<line x1="192" y1="145" x2="210" y2="160" stroke="#fff" stroke-width="2" opacity="0.6"/>');
    p.push('<line x1="228" y1="145" x2="210" y2="160" stroke="#fff" stroke-width="2" opacity="0.6"/>');
    p.push('</g>');
    p.push('<g data-part="conduction" class="la-pulse" style="animation-delay:-0.4s">');
    p.push('<path d="M210 104 L210 150 L188 176 M210 150 L232 176" fill="none" stroke="#ffe08a" stroke-width="2.2" stroke-dasharray="4 3" stroke-linecap="round"/>');
    p.push('<circle cx="210" cy="104" r="4" fill="#ffe08a"/>');
    p.push('<circle cx="188" cy="176" r="3" fill="#ffe08a"/><circle cx="232" cy="176" r="3" fill="#ffe08a"/>');
    p.push('</g>');
    // interstitium / fibrosis
    const fib = [[172, 160], [245, 170], [200, 205], [230, 130], [260, 200], [160, 195], [215, 235], [150, 130]];
    const nTips = i === 4 ? 6 : i === 3 ? 4 : i === 2 ? 2 : 1;
    p.push('<g data-part="interstitium">');
    for (let k = 0; k < nTips; k++) {
      p.push('<circle class="la-pulse" style="animation-delay:-' + (k * 0.35).toFixed(1) + 's" cx="' + fib[k][0] + '" cy="' + fib[k][1] + '" r="3.5" fill="#d5a56b" opacity="' + (i >= 3 ? 0.8 : 0.45) + '"/>');
    }
    p.push('</g>');
    p.push("</g>");
    return svgWrap(p.join(""));
  }

  function systemSvg(i) {
    const widths = [2, 3.2, 3, 2.5, 2];
    const opacity = [0.9, 0.95, 0.9, 0.78, 0.65];
    const loopA = "M115 150 C 80 80, 185 50, 210 110 C 235 50, 340 80, 305 150 C 340 220, 235 250, 210 190 C 185 250, 80 220, 115 150 Z";
    const loopB = "M105 180 C 60 130, 130 80, 190 120 C 220 140, 260 140, 290 120 C 350 80, 370 160, 310 200 C 260 235, 160 235, 105 180 Z";
    let p = [];
    p.push('<path class="la-flow" data-part="arteries" d="' + loopA + '" fill="none" stroke="#cc6f63" stroke-width="' + widths[i] + '" opacity="' + opacity[i] + '" stroke-linecap="round"/>');
    p.push('<path class="la-flow" data-part="arteries" style="animation-delay:-1.2s" d="' + loopB + '" fill="none" stroke="#6888b1" stroke-width="' + (widths[i] * 0.8).toFixed(1) + '" opacity="' + (opacity[i] * 0.8) + '" stroke-linecap="round"/>');
    p.push('<path class="la-flow" data-part="lymph" style="animation-delay:-0.6s" d="M60 230 C 140 268, 280 268, 360 226" fill="none" stroke="#7fae97" stroke-width="2.2" stroke-dasharray="4 5" opacity="' + (i === 4 ? 0.45 : 0.8) + '" stroke-linecap="round"/>');
    const beatCls = i >= 3 ? "la-beat-weak" : "la-beat";
    p.push('<g data-part="heart" transform="translate(210 150)">');
    p.push('<circle class="' + beatCls + '" r="34" fill="#c95555" stroke="#fff" stroke-width="3"/>');
    p.push('<path d="M0 -15 C -16 -34, -44 -10, -4 18 C 36 -10, 16 -34, 0 -15 Z" fill="#fff" opacity="0.82"/>');
    p.push("</g>");
    const beds = [[105, 150], [305, 150], [140, 95], [285, 208], [190, 238], [240, 72]];
    const nBeds = [2, 6, 5, 4, 2][i];
    for (let k = 0; k < nBeds; k++) {
      p.push('<circle class="la-pulse" data-part="capillary-bed" style="animation-delay:-' + (k * 0.3).toFixed(1) + 's" cx="' + beds[k][0] + '" cy="' + beds[k][1] + '" r="5" fill="#e0a65f" opacity="' + (i === 4 ? 0.45 : 0.8) + '"/>');
    }
    const bloodPts = [[170, 88], [255, 112], [302, 188], [138, 204], [212, 240], [300, 122]];
    const nBlood = [2, 5, 5, 4, 2][i];
    for (let k = 0; k < nBlood; k++) {
      p.push('<circle class="la-pulse" data-part="blood" style="animation-delay:-' + (k * 0.4).toFixed(1) + 's" cx="' + bloodPts[k][0] + '" cy="' + bloodPts[k][1] + '" r="3.4" fill="#b8433f" opacity="' + (i === 4 ? 0.5 : 0.85) + '"/>');
    }
    return svgWrap(p.join(""));
  }

  function humanSvg(i) {
    const scales = [0.64, 0.82, 1, 1, 0.97];
    const colors = ["#a7cdb6", "#82b79a", "#4f9b7f", "#c08a4b", "#998f7f"];
    const col = colors[i];
    const bodyPath = "M210 112 C 178 112, 168 138, 166 172 L 160 236 C 160 250, 174 252, 178 238 L 188 190 L 196 240 L 194 268 C 194 280, 214 280, 214 268 L 216 222 L 218 268 C 218 280, 238 280, 238 268 L 236 240 L 244 190 L 254 238 C 258 252, 272 250, 272 236 L 266 172 C 264 138, 244 112, 210 112 Z";
    let p = [];
    p.push('<ellipse cx="210" cy="275" rx="68" ry="9" fill="#3f5a4d" opacity="0.12"/>');
    p.push('<g transform="translate(210 278) scale(' + scales[i] + ') translate(-210 -278)">');
    p.push('<circle class="la-breathe" cx="210" cy="82" r="24" fill="' + col + '"/>');
    p.push('<path class="la-breathe" data-part="bones-muscles" d="' + bodyPath + '" fill="' + col + '"/>');
    p.push('<path data-part="skin" d="' + bodyPath + '" fill="none" stroke="#e0b98a" stroke-width="3" opacity="' + (i === 4 ? 0.45 : 0.7) + '"/>');
    p.push('<path data-part="bones-muscles" d="M172 152 C 150 168, 140 194, 142 214" fill="none" stroke="' + col + '" stroke-width="14" stroke-linecap="round"/>');
    p.push('<path data-part="bones-muscles" d="M248 152 C 270 168, 280 194, 278 214" fill="none" stroke="' + col + '" stroke-width="14" stroke-linecap="round"/>');
    p.push('<circle class="la-pulse" data-part="brain" style="animation-delay:-0.2s" cx="210" cy="78" r="8" fill="#f2d39c" opacity="' + (i === 4 ? 0.65 : 0.95) + '"/>');
    p.push('<circle class="la-pulse" data-part="heart-lungs" style="animation-delay:-0.8s" cx="206" cy="158" r="9" fill="#f0b6a8" opacity="' + (i === 4 ? 0.6 : 0.95) + '"/>');
    p.push('<circle class="la-pulse" data-part="metabolism" style="animation-delay:-1.4s" cx="224" cy="192" r="7" fill="#b9dcc9" opacity="' + (i === 4 ? 0.55 : 0.85) + '"/>');
    p.push('<g data-part="senses"><circle cx="201" cy="79" r="2" fill="#fff" opacity="0.85"/><circle cx="219" cy="79" r="2" fill="#fff" opacity="0.85"/></g>');
    p.push("</g>");
    return svgWrap(p.join(""));
  }

  function visualSvg(levelId, i, mini) {
    let inner;
    if (levelId === "cell") inner = cellSvg(i);
    else if (levelId === "tissue") inner = tissueSvg(i);
    else if (levelId === "organ") inner = heartSvg(i);
    else if (levelId === "system") inner = systemSvg(i);
    else inner = humanSvg(i);
    return inner;
  }

  /* ---------- Rendering ---------- */

  function buildTabs() {
    tabsEl.innerHTML = LEVELS.map(function (lv, i) {
      return '<button type="button" class="chip level-tab' + (i === levelIdx ? " active" : "") + '" data-idx="' + i + '" role="tab" aria-selected="' + (i === levelIdx) + '">' + esc(lv.name) + "</button>";
    }).join("");
    Array.prototype.forEach.call(tabsEl.querySelectorAll("button"), function (btn) {
      btn.addEventListener("click", function () {
        setLevel(parseInt(btn.dataset.idx, 10));
      });
    });
  }

  function setLevel(i) {
    stopPlay();
    levelIdx = i;
    stageIdx = 0;
    compIdx = 0;
    Array.prototype.forEach.call(tabsEl.querySelectorAll("button"), function (b, k) {
      b.classList.toggle("active", k === levelIdx);
      b.setAttribute("aria-selected", k === levelIdx ? "true" : "false");
    });
    renderAll();
  }

  function renderLevelIntro() {
    const lv = currentLevel();
    introEl.innerHTML = '<strong>' + esc(lv.representative) + "</strong>　" + esc(lv.intro);
  }

  function renderStage() {
    const lv = currentLevel();
    const st = lv.stages[stageIdx];
    visualEl.innerHTML = visualSvg(lv.id, stageIdx, false);
    applyPartHighlight();
    levelLabelEl.textContent = lv.name + " · " + lv.representative;
    titleEl.textContent = st.name;
    stageLabelEl.textContent = st.label;
    summaryEl.textContent = st.summary;
    progressBar.style.width = (((stageIdx + 1) / lv.stages.length) * 100).toFixed(1) + "%";
    detailEl.innerHTML =
      '<div class="concept-meta-label">当前阶段</div>'
      + '<h3>' + esc(st.name) + ' <span class="life-stage-tag">' + esc(st.label) + "</span></h3>"
      + "<p>" + esc(st.detail) + "</p>"
      + ((st.keys && st.keys.length) ? '<ul class="life-keypoints">' + st.keys.map(function (k) { return "<li>" + esc(k) + "</li>"; }).join("") + "</ul>" : "");
    // stage components
    stageCompsEl.innerHTML = lv.components.map(function (c, k) {
      return '<button type="button" class="life-stage-comp' + (k === compIdx ? " active" : "") + '" data-idx="' + k + '">'
        + '<span class="life-comp-name">' + esc(c.name) + "</span>"
        + '<span class="life-comp-text">' + esc(c.features[stageIdx]) + "</span></button>";
    }).join("");
    Array.prototype.forEach.call(stageCompsEl.querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () {
        compIdx = parseInt(b.dataset.idx, 10);
        renderStageComponentsSelection();
        renderComponents();
        renderComponentDetail();
        applyPartHighlight();
      });
    });
    // active thumb
    Array.prototype.forEach.call(thumbsEl.querySelectorAll("button"), function (b, k) {
      b.classList.toggle("active", k === stageIdx);
    });
    renderComponentDetail();
  }

  function renderStageComponentsSelection() {
    Array.prototype.forEach.call(stageCompsEl.querySelectorAll("button"), function (b, k) {
      b.classList.toggle("active", k === compIdx);
    });
  }

  function buildThumbs() {
    const lv = currentLevel();
    thumbsEl.innerHTML = lv.stages.map(function (st, i) {
      return '<button type="button" class="life-thumb' + (i === stageIdx ? " active" : "") + '" data-idx="' + i + '" aria-label="' + esc(st.name) + '">'
        + visualSvg(lv.id, i, true)
        + '<strong>' + esc(st.name) + "</strong><span>" + esc(st.label) + "</span></button>";
    }).join("");
    Array.prototype.forEach.call(thumbsEl.querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () {
        setStage(parseInt(b.dataset.idx, 10));
      });
    });
  }

  function renderComponents() {
    const lv = currentLevel();
    compsEl.innerHTML = lv.components.map(function (c, i) {
      return '<button type="button" class="chip life-comp-chip' + (i === compIdx ? " active" : "") + '" data-idx="' + i + '">'
        + '<span class="dot" style="background:' + (i % 2 ? "#bf7d3b" : "#2f7d5b") + '"></span>' + esc(c.name) + "</button>";
    }).join("");
    Array.prototype.forEach.call(compsEl.querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () {
        compIdx = parseInt(b.dataset.idx, 10);
        renderComponents();
        renderStageComponentsSelection();
        renderComponentDetail();
        applyPartHighlight();
      });
    });
  }

  function renderComponentDetail() {
    const lv = currentLevel();
    const c = lv.components[compIdx];
    if (!c) { compDetailEl.innerHTML = ""; return; }
    compDetailEl.innerHTML =
      '<div class="concept-meta-label">组成部件</div>'
      + '<h3>' + esc(c.name) + "</h3>"
      + '<p class="life-comp-desc">' + esc(c.desc) + "</p>"
      + '<div class="life-comp-stages">'
      + lv.stages.map(function (st, i) {
        return '<button type="button" class="life-comp-stage' + (i === stageIdx ? " active" : "") + '" data-idx="' + i + '">'
          + "<h4>" + esc(st.name) + " · " + esc(st.label) + "</h4>"
          + "<p>" + esc(c.features[i]) + "</p></button>";
      }).join("") + "</div>";
    Array.prototype.forEach.call(compDetailEl.querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () {
        setStage(parseInt(b.dataset.idx, 10));
      });
    });
  }

  function setStage(i) {
    const lv = currentLevel();
    stageIdx = Math.max(0, Math.min(lv.stages.length - 1, i));
    if (playing) restartTimer();
    renderStage();
    renderComponentDetail();
  }

  function applyPartHighlight() {
    const lv = currentLevel();
    const c = lv.components[compIdx];
    if (!c) return;
    const nodes = visualEl.querySelectorAll("[data-part]");
    if (!nodes.length) return;
    Array.prototype.forEach.call(nodes, function (n) {
      const match = n.getAttribute("data-part") === c.id;
      n.classList.toggle("part-hi", match);
      n.classList.toggle("part-lo", !match);
    });
  }

  function renderAll() {
    buildTabs();
    renderLevelIntro();
    renderStage();
    buildThumbs();
    renderComponents();
    renderComponentDetail();
  }

  /* ---------- Playback ---------- */

  function updatePlayBtn() {
    if (!playBtn) return;
    playBtn.textContent = playing ? "⏸ 暂停" : "▶ 播放一生";
  }

  function stopPlay() {
    playing = false;
    if (timer) { clearInterval(timer); timer = null; }
    updatePlayBtn();
  }

  function startPlay() {
    const lv = currentLevel();
    if (stageIdx >= lv.stages.length - 1) setStage(0);
    playing = true;
    updatePlayBtn();
    restartTimer();
  }

  function restartTimer() {
    if (timer) clearInterval(timer);
    timer = setInterval(function () {
      const lv = currentLevel();
      if (stageIdx < lv.stages.length - 1) {
        stageIdx += 1;
        renderStage();
        renderComponentDetail();
      } else {
        stopPlay();
      }
    }, STAGE_MS);
  }

  if (playBtn) {
    playBtn.addEventListener("click", function () {
      if (playing) stopPlay(); else startPlay();
    });
  }
  if (restartBtn) {
    restartBtn.addEventListener("click", function () {
      stopPlay();
      stageIdx = 0;
      renderStage();
      renderComponentDetail();
      startPlay();
    });
  }

  renderAll();
})();
