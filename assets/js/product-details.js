(() => {
  const catalog = window.SecondHandTechCatalog;
  if (!catalog) return;

  const params = new URLSearchParams(window.location.search);
  const product = catalog.products.find((item) => item.id === params.get("id")) || catalog.products[0];
  const setText = (selector, value) => {
    const element = document.querySelector(selector);
    if (element) element.textContent = value;
  };

  document.title = `${product.name} — SecondHand Tech`;
  setText("#detail-breadcrumb", product.name);
  setText("#detail-category", product.categoryLabel);
  setText("#detail-name", product.name);
  setText("#detail-brand", `${product.brand} · Second-hand demo product`);
  setText("#detail-description", product.description);
  setText("#detail-price", catalog.money.format(product.price));
  setText("#detail-reference", catalog.money.format(product.referencePrice));
  setText("#detail-condition", product.condition);
  setText("#detail-condition-badge", product.condition.toUpperCase());
  setText("#detail-warranty", product.warranty);
  setText("#detail-availability", product.availability);
  setText("#detail-wear", product.wear);

  const mainImage = document.querySelector("#detail-main-image");
  mainImage.src = product.gallery[0];
  mainImage.alt = product.alt;

  const thumbnails = document.querySelector("#detail-thumbnails");
  product.gallery.forEach((image, index) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = index === 0 ? "detail-thumbnail is-active" : "detail-thumbnail";
    button.setAttribute("aria-label", `View product image ${index + 1}`);
    button.innerHTML = `<img src="${image}" alt="">`;
    button.addEventListener("click", () => {
      mainImage.src = image;
      thumbnails.querySelectorAll(".detail-thumbnail").forEach((thumbnail) => thumbnail.classList.remove("is-active"));
      button.classList.add("is-active");
    });
    thumbnails.append(button);
  });

  const specs = document.querySelector("#detail-specs");
  product.specs.forEach((spec) => {
    const item = document.createElement("li");
    item.textContent = spec;
    specs.append(item);
  });

  const addButton = document.querySelector("#detail-add");
  addButton.dataset.product = product.name;
  addButton.dataset.price = String(product.price);
  addButton.dataset.image = product.image;
  addButton.dataset.condition = product.condition;
  addButton.dataset.category = product.categoryLabel;

  const related = catalog.products.filter((item) =>
    item.id !== product.id && item.category === product.category
  );
  const fallback = catalog.products.filter((item) => item.id !== product.id);
  const relatedProducts = (related.length ? related : fallback).slice(0, 4);
  const relatedContainer = document.querySelector("#related-products");
  relatedProducts.forEach((item) => relatedContainer.append(catalog.createProductCard(item)));
})();
