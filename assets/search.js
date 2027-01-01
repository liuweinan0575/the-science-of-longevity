(function () {
  var index = window.SEARCH_INDEX || [];
  var input = document.getElementById('search-input');
  var form = document.getElementById('search-form');
  var results = document.getElementById('search-results');
  var chips = document.getElementById('search-chips');
  if (!input || !results) return;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function termsOf(q) {
    return q.trim().toLowerCase().split(/\s+/).filter(function (t) { return t.length > 0; });
  }

  function countOcc(hay, needle) {
    var n = 0, pos = 0;
    while (true) {
      var i = hay.indexOf(needle, pos);
      if (i < 0) break;
      n += 1;
      pos = i + needle.length;
    }
    return n;
  }

  function makeSnippet(text, terms) {
    var low = text.toLowerCase();
    var first = -1;
    for (var i = 0; i < terms.length; i++) {
      var p = low.indexOf(terms[i]);
      if (p >= 0 && (first < 0 || p < first)) first = p;
    }
    if (first < 0) first = 0;
    var start = Math.max(0, first - 55);
    var end = Math.min(text.length, first + 115);
    var s = text.slice(start, end);
    var out = esc(s);
    // highlight terms from longest to shortest to avoid nesting issues
    var sorted = terms.slice().sort(function (a, b) { return b.length - a.length; });
    sorted.forEach(function (t) {
      if (!t) return;
      var re = new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi');
      out = out.replace(re, function (m) { return '<mark>' + m + '</mark>'; });
    });
    return (start > 0 ? '…' : '') + out + (end < text.length ? '…' : '');
  }

  function search(q) {
    var terms = termsOf(q);
    if (!terms.length) {
      results.innerHTML = '<p class="search-hint">输入关键词开始搜索。多个关键词用空格分隔，会同时匹配。</p>';
      return;
    }
    var hits = [];
    for (var i = 0; i < index.length; i++) {
      var doc = index[i];
      var title = doc.t || '';
      var head = doc.h || '';
      var body = doc.s || '';
      var combined = (title + ' ' + head + ' ' + body).toLowerCase();
      var ok = true;
      var score = 0;
      for (var j = 0; j < terms.length; j++) {
        if (combined.indexOf(terms[j]) < 0) { ok = false; break; }
        score += countOcc(title.toLowerCase(), terms[j]) * 8;
        score += countOcc(head.toLowerCase(), terms[j]) * 5;
        score += Math.min(30, countOcc(body.toLowerCase(), terms[j]));
      }
      if (!ok) continue;
      if (terms.length > 1 && body.toLowerCase().indexOf(q.trim().toLowerCase()) >= 0) score += 12;
      hits.push({ doc: doc, score: score });
    }
    hits.sort(function (a, b) { return b.score - a.score; });
    var total = hits.length;
    if (!total) {
      results.innerHTML = '<p class="search-empty">没有找到包含「' + esc(q) + '」的内容。试试更短的关键词，或使用 <a href="knowledge.html">知识图谱</a> 浏览概念。</p>';
      return;
    }
    var shown = hits.slice(0, 40);
    var html = '<p class="search-count">找到 <strong>' + total + '</strong> 个相关段落' +
      (total > shown.length ? '（显示前 ' + shown.length + ' 个）' : '') + '</p>';
    html += '<ol class="search-list">';
    shown.forEach(function (h) {
      var d = h.doc;
      html += '<li class="search-item">' +
        '<div class="search-meta"><span>' + esc(d.p || '') + '</span></div>' +
        '<a class="search-title" href="' + esc(d.u) + '">' + esc(d.t) + '</a>' +
        (d.h && d.h !== d.t ? '<div class="search-section">' + esc(d.h) + '</div>' : '') +
        '<p class="search-snippet">' + makeSnippet(d.s || '', terms) + '</p>' +
        '</li>';
    });
    html += '</ol>';
    results.innerHTML = html;
  }

  function setQuery(q, updateUrl) {
    input.value = q;
    search(q);
    if (updateUrl && window.history && history.replaceState) {
      var url = q.trim() ? ('?q=' + encodeURIComponent(q.trim())) : window.location.pathname;
      history.replaceState(null, '', url);
    }
  }

  var timer = null;
  input.addEventListener('input', function () {
    clearTimeout(timer);
    var q = input.value;
    timer = setTimeout(function () { setQuery(q, true); }, 140);
  });
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      clearTimeout(timer);
      setQuery(input.value, true);
    });
  }
  if (chips) {
    chips.addEventListener('click', function (e) {
      var t = e.target.closest('button[data-q]');
      if (!t) return;
      setQuery(t.getAttribute('data-q'), true);
      input.focus();
    });
  }
  var m = new URLSearchParams(window.location.search).get('q');
  if (m) { setQuery(m, false); }
})();
