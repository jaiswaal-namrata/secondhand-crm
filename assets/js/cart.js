(() => {
  const cartKey = "reboot-demo-cart";
  const money = new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0
  });
  const list = document.querySelector("#cart-items");
  const emptyState = document.querySelector("#cart-empty");
  const subtotalElement = document.querySelector("#cart-subtotal");
  const shippingElement = document.querySelector("#cart-shipping");
  const totalElement = document.querySelector("#cart-total");
  const hint = document.querySelector("#shipping-hint");
  const checkoutLink = document.querySelector("#checkout-link");
  const itemCountElement = document.querySelector("#cart-item-count");
  const countElement = document.querySelector(".cart-count");
  const cartLink = document.querySelector(".cart-link");
  const toast = document.querySelector(".toast-message");

  const readCart = () => {
    try {
      const saved = JSON.parse(localStorage.getItem(cartKey) || "[]");
      return Array.isArray(saved) ? saved.filter((item) =>
        item && typeof item.name === "string" && Number.isFinite(Number(item.price)) &&
        Number.isInteger(Number(item.quantity)) && Number(item.quantity) > 0
      ).map((item) => ({
        ...item,
        price: Number(item.price),
        quantity: Number(item.quantity)
      })) : [];
    } catch (error) {
      console.error("Could not read the demo shopping bag.", error);
      showMessage("Your saved bag could not be read. You can continue browsing and add items again.");
      return [];
    }
  };

  const showMessage = (message) => {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("is-visible");
  };

  const saveCart = (cart) => {
    try {
      localStorage.setItem(cartKey, JSON.stringify(cart));
      return true;
    } catch (error) {
      console.error("Could not update the demo shopping bag.", error);
      showMessage("Your browser couldn't save this bag change.");
      return false;
    }
  };

  const updateBagCount = (cart) => {
    const count = cart.reduce((total, item) => total + Number(item.quantity), 0);
    countElement.textContent = String(count);
    cartLink.setAttribute("aria-label", `Shopping bag, ${count} ${count === 1 ? "item" : "items"}`);
  };

  const render = () => {
    const cart = readCart();
    const subtotal = cart.reduce((total, item) => total + Number(item.price) * Number(item.quantity), 0);
    const itemCount = cart.reduce((total, item) => total + Number(item.quantity), 0);
    const shipping = subtotal === 0 || subtotal >= 2500 ? 0 : 99;
    list.replaceChildren();
    emptyState.hidden = cart.length > 0;
    checkoutLink.classList.toggle("is-disabled", cart.length === 0);
    checkoutLink.setAttribute("aria-disabled", String(cart.length === 0));
    checkoutLink.tabIndex = cart.length === 0 ? -1 : 0;

    cart.forEach((item) => {
      const row = document.createElement("article");
      row.className = "cart-item";
      const image = document.createElement("img");
      image.className = "cart-item-image";
      image.alt = item.name;
      image.src = typeof item.image === "string" && item.image.startsWith("https://images.unsplash.com/")
        ? item.image
        : "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=240&q=70";
      image.loading = "lazy";

      const description = document.createElement("div");
      description.className = "cart-item-description";
      const name = document.createElement("h2");
      name.textContent = item.name;
      const category = document.createElement("span");
      category.textContent = `${item.category || "Computer accessory"} · ${item.condition || "Good"}`;
      const unitPrice = document.createElement("strong");
      unitPrice.textContent = money.format(Number(item.price));
      description.append(name, category, unitPrice);

      const quantity = document.createElement("div");
      quantity.className = "cart-quantity";
      quantity.setAttribute("aria-label", `Quantity for ${item.name}`);
      const decrease = document.createElement("button");
      decrease.type = "button";
      decrease.dataset.cartAction = "decrease";
      decrease.dataset.productName = item.name;
      decrease.setAttribute("aria-label", `Decrease ${item.name} quantity`);
      decrease.innerHTML = '<i class="bi bi-dash"></i>';
      const quantityValue = document.createElement("span");
      quantityValue.textContent = String(item.quantity);
      const increase = document.createElement("button");
      increase.type = "button";
      increase.dataset.cartAction = "increase";
      increase.dataset.productName = item.name;
      increase.setAttribute("aria-label", `Increase ${item.name} quantity`);
      increase.innerHTML = '<i class="bi bi-plus"></i>';
      quantity.append(decrease, quantityValue, increase);

      const lineTotal = document.createElement("strong");
      lineTotal.className = "cart-item-total";
      lineTotal.textContent = money.format(Number(item.price) * Number(item.quantity));
      const remove = document.createElement("button");
      remove.type = "button";
      remove.className = "cart-remove";
      remove.dataset.cartAction = "remove";
      remove.dataset.productName = item.name;
      remove.setAttribute("aria-label", `Remove ${item.name} from bag`);
      remove.innerHTML = '<i class="bi bi-trash3"></i>';

      row.append(image, description, quantity, lineTotal, remove);
      list.append(row);
    });

    itemCountElement.textContent = String(itemCount);
    subtotalElement.textContent = money.format(subtotal);
    shippingElement.textContent = shipping === 0 ? "Free" : money.format(shipping);
    totalElement.textContent = money.format(subtotal + shipping);
    hint.textContent = subtotal >= 2500
      ? "Your order qualifies for free shipping."
      : `Add ${money.format(2500 - subtotal)} more for free shipping.`;
    updateBagCount(cart);
  };

  checkoutLink.addEventListener("click", (event) => {
    if (checkoutLink.getAttribute("aria-disabled") === "true") event.preventDefault();
  });

  list.addEventListener("click", (event) => {
    const button = event.target.closest("[data-cart-action]");
    if (!button) return;
    const cart = readCart();
    const index = cart.findIndex((item) => item.name === button.dataset.productName);
    if (index < 0) return;
    if (button.dataset.cartAction === "remove") {
      cart.splice(index, 1);
    } else if (button.dataset.cartAction === "increase") {
      cart[index].quantity += 1;
    } else if (button.dataset.cartAction === "decrease") {
      cart[index].quantity = Math.max(1, cart[index].quantity - 1);
    }
    if (saveCart(cart)) render();
  });

  window.addEventListener("storage", (event) => {
    if (event.key === cartKey) render();
  });

  render();
})();
