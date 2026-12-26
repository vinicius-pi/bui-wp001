// Read the checked table once, before the reader sorts it. Works on file://.
(() => {
  "use strict";
  const records = new Map();
  for (const row of document.querySelectorAll("#summary tbody tr")) {
    const [name, price, hours, share, count] = Array.from(row.cells, c => c.textContent);
    records.set(row.dataset.code, {price, hours, share, count, thin: name.endsWith("†")});
  }
  const stats = Array.from(document.querySelectorAll(".stat"));
  const picks = stats.map(stat => stat.querySelector("select"));
  const title = document.querySelector(".question h1");
  const defaults = picks.map(pick => pick.value);

  function render() {
    const pair = picks.map(pick => records.get(pick.value));
    const samePrice = pair[0].price === pair[1].price;
    title.textContent = samePrice ? "What does " + pair[0].price + " cost in hours?"
      : "What does ChatGPT Pro cost in hours?";
    const ceiling = 10 * Math.ceil(Math.max(...pair.map(row => Number(row.hours))) / 10);
    stats.forEach((stat, i) => {
      const row = pair[i];
      const pick = picks[i];
      stat.querySelector(".choice span").textContent = pick.selectedOptions[0].textContent;
      for (const option of pick.options) option.disabled = option.value === picks[1-i].value;
      stat.classList.toggle("triple", Number(row.hours) >= 100);
      stat.querySelector("strong").textContent = row.hours;
      const sample = stat.querySelector(".sample");
      sample.firstElementChild.textContent = (samePrice ? "" : row.price + " · ") + row.share + " of monthly pay";
      sample.lastElementChild.textContent = row.count + " responses";
      stat.querySelector(".caution").hidden = !row.thin;
      const ticks = Array.from({length: 41}, (_, j) => {
        const tick = document.createElement("i");
        if (j * ceiling / 40 <= Number(row.hours)) tick.className = "lit";
        return tick;
      });
      stat.querySelector(".scale").replaceChildren(...ticks);
      pick.hidden = false;
    });
  }
  function restore() {
    const codes = location.hash.slice(1).split("-");
    const valid = codes.length === 2 && codes[0] !== codes[1] && codes.every(code => records.has(code));
    picks.forEach((pick, i) => { pick.value = valid ? codes[i] : defaults[i]; });
    render();
  }
  for (const pick of picks) {
    pick.addEventListener("change", () => {
      render();
      location.hash = picks.map(p => p.value).join("-");
    });
  }
  window.addEventListener("hashchange", () => {
    if (location.hash.includes("-") || !location.hash) restore();
  });
  restore();
})();
