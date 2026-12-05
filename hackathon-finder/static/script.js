const cards = [...document.querySelectorAll(".card")];
const searchBox = document.getElementById("search");
const countrySelect = document.getElementById("country");
const chips = [...document.querySelectorAll(".chip[data-tag]")];
const countText = document.getElementById("count");
const emptyText = document.getElementById("empty");
const activeTags = new Set();

function applyFilters() {
  const query = searchBox.value.trim().toLowerCase();
  const country = countrySelect.value;
  let shown = 0;

  cards.forEach(card => {
    const matchesText = !query || card.dataset.search.includes(query);
    const matchesCountry = !country || card.dataset.country === country;
    const cardTags = card.dataset.tags.split("|");
    const matchesTags = [...activeTags].every(t => cardTags.includes(t));

    const visible = matchesText && matchesCountry && matchesTags;
    card.hidden = !visible;
    if (visible) shown++;
  });

  countText.textContent = `Showing ${shown} of ${cards.length} hackathons`;
  emptyText.hidden = shown !== 0;
}

searchBox.addEventListener("input", applyFilters);
countrySelect.addEventListener("change", applyFilters);

chips.forEach(chip => {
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

document.getElementById("reset").addEventListener("click", () => {
  searchBox.value = "";
  countrySelect.value = "";
  activeTags.clear();
  chips.forEach(c => c.classList.remove("active"));
  applyFilters();
});

applyFilters();