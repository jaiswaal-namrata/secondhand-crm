(() => {
  const grid = document.querySelector("#product-grid");
  const catalog = window.SecondHandTechCatalog;
  const cards = catalog.products.map(catalog.createProductCard);
  cards.forEach((card) => grid.append(card));
  const filterButtons = Array.from(document.querySelectorAll(".filter-chip"));
  const searchInput = document.querySelector("#catalog-search");
  const sortSelect = document.querySelector("#product-sort");
  const resultCount = document.querySelector("#result-count");
  const visibleCount = document.querySelector("#visible-count");
  const noResults = document.querySelector(".no-results");
  const clearFiltersButton = document.querySelector(".clear-filters");
  const params = new URLSearchParams(window.location.search);
  const requestedCategory = params.get("category");
  let activeCategory = filterButtons.some((button) => button.dataset.filter === requestedCategory)
    ? requestedCategory
    : "all";

  const render = () => {
    const searchTerm = searchInput.value.trim().toLocaleLowerCase();
    const matchingCards = cards.filter((card) => {
      const matchesCategory = activeCategory === "all" || card.dataset.category === activeCategory;
      const matchesSearch = card.dataset.name.toLocaleLowerCase().includes(searchTerm);
      return matchesCategory && matchesSearch;
    });

    const sortMode = sortSelect.value;
    matchingCards.sort((first, second) => {
      if (sortMode === "price-low") return Number(first.dataset.price) - Number(second.dataset.price);
      if (sortMode === "price-high") return Number(second.dataset.price) - Number(first.dataset.price);
      if (sortMode === "newest") return Number(second.dataset.added) - Number(first.dataset.added);
      return cards.indexOf(first) - cards.indexOf(second);
    });

    cards.forEach((card) => { card.hidden = !matchingCards.includes(card); });
    matchingCards.forEach((card) => grid.append(card));
    resultCount.textContent = String(matchingCards.length);
    visibleCount.textContent = String(matchingCards.length);
    noResults.hidden = matchingCards.length !== 0;
  };

  filterButtons.forEach((button) => {
    button.addEventListener("click", () => {
      activeCategory = button.dataset.filter;
      filterButtons.forEach((filterButton) => {
        const isActive = filterButton === button;
        filterButton.classList.toggle("is-active", isActive);
        filterButton.setAttribute("aria-pressed", String(isActive));
      });
      render();
    });
  });

  searchInput.addEventListener("input", render);
  sortSelect.addEventListener("change", render);
  clearFiltersButton.addEventListener("click", () => {
    activeCategory = "all";
    searchInput.value = "";
    sortSelect.value = "featured";
    filterButtons.forEach((button) => {
      const isAll = button.dataset.filter === "all";
      button.classList.toggle("is-active", isAll);
      button.setAttribute("aria-pressed", String(isAll));
    });
    render();
  });

  if (requestedCategory) {
    const matchingFilter = filterButtons.find((button) => button.dataset.filter === activeCategory);
    if (matchingFilter) matchingFilter.click();
  } else {
    render();
  }
})();
