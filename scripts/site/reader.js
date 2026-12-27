// The chapter links and numbered citations also work without scripting.
(() => {
  "use strict";
  const print = document.querySelector(".print");
  print.hidden = false;
  print.addEventListener("click", () => window.print());

  // The printed cover has its own caption. Omit the jump to the screen-only
  // credit, and keep disk and loopback addresses out of local PDF proofs.
  const local = location.protocol === "file:" || ["localhost", "127.0.0.1", "[::1]"].includes(location.hostname);
  const omitted = new Map();
  window.addEventListener("beforeprint", () => {
    for (const link of document.querySelectorAll("a[href]")) {
      const href = link.getAttribute("href");
      const localFile = local && !href.startsWith("#") && (link.origin === location.origin || link.protocol === "file:");
      if (href !== "#art" && !localFile) continue;
      omitted.set(link, href);
      link.removeAttribute("href");
    }
  });
  window.addEventListener("afterprint", () => {
    for (const [link, href] of omitted) link.setAttribute("href", href);
    omitted.clear();
  });

  const nav = document.querySelector(".toc");
  const toggle = nav.querySelector("button");
  const links = Array.from(nav.querySelectorAll("ol a"));
  const chapters = links.map(link => document.getElementById(link.hash.slice(1)));
  const compact = matchMedia("(max-width: 960px)");
  toggle.hidden = false;
  const expanded = () => toggle.getAttribute("aria-expanded") === "true";
  const close = () => toggle.setAttribute("aria-expanded", "false");
  toggle.addEventListener("click", () => toggle.setAttribute("aria-expanded", String(!expanded())));
  nav.addEventListener("click", e => { if (e.target.closest("a")) close(); });
  nav.addEventListener("keydown", e => {
    if (e.key === "Escape" && expanded()) { close(); toggle.focus(); }
  });
  document.addEventListener("click", e => { if (!nav.contains(e.target)) close(); });
  nav.addEventListener("focusout", e => { if (!nav.contains(e.relatedTarget)) close(); });
  compact.addEventListener("change", close);

  // On short lines readers can compare a few related measures at a time.
  // Column one stays visible. The complete table is also the no-script fallback.
  const views = {
    "table-1": {Plans: [4,5,7], Pro: [6,7,8], "Go & Plus": [4,5,9], Pay: [2,3]},
    "table-2": {Results: [2,3,4], Checks: [5,6], "Partial ρ": [7,8]},
    "table-3": {Bounds: [4,5], "No assumption": [2,3], Observed: [6]},
    "table-4": {Interviews: [2,3], Difference: [4], Income: [5,6]},
    "table-5": {Prices: [2,3], Budget: [4,5], Tokens: [6]}
  };
  for (const table of document.querySelectorAll(".exhibit table")) {
    const id = table.getAttribute("aria-labelledby");
    if (!views[id]) continue;
    const region = table.parentElement;
    const bar = document.createElement("div");
    bar.className = "column-choices screen";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Columns in " + id.replace("-", " "));
    function select(button, columns) {
      for (const other of bar.children) other.setAttribute("aria-pressed", String(other === button));
      for (const row of table.rows) {
        for (const cell of row.cells) {
          cell.classList.toggle("outside", !!columns && cell.cellIndex > 0 && !columns.includes(cell.cellIndex+1));
        }
      }
      region.classList.toggle("subset", !!columns);
      region.scrollLeft = 0;
    }
    for (const [label, columns] of Object.entries({...views[id], All: null})) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = label;
      button.addEventListener("click", () => select(button, columns));
      bar.append(button);
    }
    region.before(bar);
    select(bar.firstElementChild, Object.values(views[id])[0]);
  }

  let active = null;
  function markSection() {
    const line = Math.min(140, innerHeight / 4);
    let index = chapters.findLastIndex(h => h.getBoundingClientRect().top <= line);
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 2) index = links.length - 1;
    const link = links[Math.max(index, 0)];
    if (link === active) return;
    if (active) active.removeAttribute("aria-current");
    link.setAttribute("aria-current", "location");
    active = link;
    if (!compact.matches && !nav.contains(document.activeElement)) {
      const offset = link.getBoundingClientRect().top - nav.getBoundingClientRect().top;
      if (offset < 0 || offset + link.offsetHeight > nav.clientHeight) {
        nav.scrollTop += offset - nav.clientHeight / 2;
      }
    }
  }
  window.addEventListener("scroll", markSection, {passive:true});
  window.addEventListener("resize", markSection);
  window.addEventListener("pageshow", markSection);
  markSection();

  const note = document.getElementById("source-note");
  if (!note || !note.showModal) return;
  const full = note.querySelector(".reference-link");
  full.addEventListener("click", () => note.close());
  note.addEventListener("click", event => {
    const box = note.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) note.close();
  });
  for (const link of document.querySelectorAll(".cite a")) {
    link.setAttribute("aria-haspopup", "dialog");
    link.setAttribute("aria-label", "Reference " + link.textContent);
    link.addEventListener("click", e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const ref = document.getElementById(link.hash.slice(1));
      if (!ref) return;
      e.preventDefault();
      note.querySelector("strong").textContent = "Reference " + link.textContent;
      note.querySelector(".source-text").replaceChildren(...Array.from(ref.childNodes, n => n.cloneNode(true)));
      full.href = link.hash;
      note.showModal();
    });
  }
})();
