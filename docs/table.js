// Sort and filter tables, copy BibTeX. Every page reads the same with JavaScript off.
(function () {
  "use strict";
  var num = function (s) {
    if (s === "NA") return null;
    var value = s.replace(/^\$|%$/g, "");
    return /^-?[\d,]*\.?\d+$/.test(value) ? parseFloat(value.replace(/,/g, "")) : NaN;
  };
  var key = function (row, i) { var c = row.cells[i]; return c.dataset.s || c.textContent.trim(); };

  document.querySelectorAll("table.sortable").forEach(function (table) {
    var body = table.tBodies[0], heads = Array.from(table.tHead.rows[0].cells);
    heads.forEach(function (th, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.append.apply(b, Array.from(th.childNodes));
      th.append(b);
      b.addEventListener("click", function () {
        var down = th.getAttribute("aria-sort") === "ascending", rows = Array.from(body.rows);
        var numeric = rows.every(function (r) { return !Number.isNaN(num(key(r, i))); });
        rows.sort(function (r, q) {
          var a = key(r, i), z = key(q, i);
          if (a === "NA" || z === "NA") return (a === "NA") - (z === "NA");   // NA stays last both ways
          var d = numeric ? num(a) - num(z) : a.localeCompare(z, "en");
          return down ? -d : d;
        });
        heads.forEach(function (h) { h.removeAttribute("aria-sort"); });
        th.setAttribute("aria-sort", down ? "descending" : "ascending");
        body.append.apply(body, rows);
      });
    });
  });

  document.querySelectorAll("form.filter").forEach(function (form) {
    var table = document.getElementById(form.dataset.for), rows = Array.from(table.tBodies[0].rows);
    var heads = Array.from(table.tHead.rows[0].cells), out = form.querySelector("output");
    var apply = function () {
      var q = form.elements.rows.value.trim().toLowerCase(), c = form.elements.cols, n = 0;
      rows.forEach(function (r) { r.hidden = !r.textContent.toLowerCase().includes(q); n += !r.hidden; });
      var words = c ? c.value.toLowerCase().split(/[\s,]+/).filter(Boolean) : [], k = 0;
      if (c) heads.forEach(function (h, i) {
        var show = i < 2 || !words.length || words.some(function (w) { return h.textContent.toLowerCase().includes(w); });
        k += show; h.hidden = !show; rows.forEach(function (r) { r.cells[i].hidden = !show; });
      });
      out.textContent = n ? n + " of " + rows.length + (c ? " rows, " + k + " of " + heads.length + " columns" : " works") : "No matches";
      if (c && words.length && k === 2) out.textContent += " · No matching data columns";
    };
    form.addEventListener("input", apply);
    form.addEventListener("reset", function () { setTimeout(apply, 0); });
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.hidden = false;
    apply();
  });

  document.querySelectorAll("button.copy").forEach(function (b) {
    var pre = document.getElementById(b.dataset.copy);
    b.hidden = false;
    b.addEventListener("click", function () {
      var select = function () { getSelection().selectAllChildren(pre); b.textContent = "Selected: press Ctrl+C"; };
      if (!navigator.clipboard) return select();
      navigator.clipboard.writeText(pre.textContent).then(function () { b.textContent = "Copied"; }, select);
    });
  });
})();
