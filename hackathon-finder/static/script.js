const grid = document.getElementById("grid");
const refreshBtn = document.getElementById("refresh");

if (refreshBtn) {
  refreshBtn.addEventListener("click", () => {
    refreshBtn.classList.add("loading");
    refreshBtn.textContent = "Refreshing...";
  });
}

if (grid) {
  const cards = [...document.querySelectorAll(".card")];
  const searchBox = document.getElementById("search");
  const countrySelect = document.getElementById("country");
  const sortSelect = document.getElementById("sort");
  const sourceBoxes = [...document.querySelectorAll('input[data-filter="source"]')];
  const formatBoxes = [...document.querySelectorAll('input[data-filter="format"]')];
  const tagChips = [...document.querySelectorAll(".chip[data-tag]")];
  const viewButtons = [...document.querySelectorAll(".view button")];
  const countText = document.getElementById("count");
  const emptyBox = document.getElementById("empty");
  const resetBtn = document.getElementById("reset");
  const sidebar = document.getElementById("sidebar");
  const filterToggle = document.getElementById("filterToggle");
  const activeTags = new Set();

  const checkedValues = boxes => new Set(boxes.filter(b => b.checked).map(b => b.value));

  function applyFilters() {
    const query = searchBox.value.trim().toLowerCase();
    const country = countrySelect ? countrySelect.value : "";
    const sources = checkedValues(sourceBoxes);
    const formats = checkedValues(formatBoxes);
    let shown = 0;

    cards.forEach(card => {
      const tags = card.dataset.tags ? card.dataset.tags.split("|") : [];
      const visible =
        (!query || card.dataset.search.includes(query)) &&
        (!country || card.dataset.country === country) &&
        (sources.size === 0 || sources.has(card.dataset.source)) &&
        (formats.size === 0 || formats.has(card.dataset.format)) &&
        [...activeTags].every(t => tags.includes(t));

      card.hidden = !visible;
      if (visible) shown++;
    });

    countText.textContent = `Showing ${shown} of ${cards.length} hackathons`;
    emptyBox.hidden = shown !== 0;
  }

  function applySort() {
    const mode = sortSelect.value;
    const byIndex = (a, b) => Number(a.dataset.index) - Number(b.dataset.index);

    [...cards]
      .sort((a, b) => {
        if (mode === "name") return a.dataset.name.localeCompare(b.dataset.name);
        if (mode === "source") {
          return a.dataset.source.localeCompare(b.dataset.source) || byIndex(a, b);
        }
        return byIndex(a, b);
      })
      .forEach(card => grid.appendChild(card));
  }

  searchBox.addEventListener("input", applyFilters);
  if (countrySelect) countrySelect.addEventListener("change", applyFilters);
  if (sortSelect) sortSelect.addEventListener("change", applySort);
  [...sourceBoxes, ...formatBoxes].forEach(box => box.addEventListener("change", applyFilters));

  tagChips.forEach(chip => {
    chip.addEventListener("click", () => {
      const tag = chip.dataset.tag;
      if (activeTags.has(tag)) {
        activeTags.delete(tag);
        chip.classList.remove("active");
      } else {
        activeTags.add(tag);
        chip.classList.add("active");
      }
      applyFilters();
    });
  });

  viewButtons.forEach(btn => {
    btn.addEventListener("click", () => {
      grid.classList.toggle("list", btn.dataset.view === "list");
      viewButtons.forEach(b => b.classList.toggle("active", b === btn));
    });
  });

  if (filterToggle && sidebar) {
    filterToggle.addEventListener("click", () => sidebar.classList.toggle("open"));
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      searchBox.value = "";
      if (countrySelect) countrySelect.value = "";
      if (sortSelect) sortSelect.value = "default";
      [...sourceBoxes, ...formatBoxes].forEach(b => (b.checked = false));
      activeTags.clear();
      tagChips.forEach(c => c.classList.remove("active"));
      applySort();
      applyFilters();
    });
  }

  applyFilters();
}