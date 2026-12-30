(() => {
  const cartKey = "reboot-demo-cart";
  const ordersKey = "reboot-demo-orders";
  const money = new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0
  });
  const form = document.querySelector("#checkout-form");
  const layout = document.querySelector("#checkout-layout");
  const emptyState = document.querySelector("#checkout-empty");
  const success = document.querySelector("#checkout-success");
  const message = document.querySelector("#checkout-message");
  const itemsContainer = document.querySelector("#checkout-items");
  const countElement = document.querySelector(".cart-count");
  const cartLink = document.querySelector(".cart-link");

  const readCart = () => {
    try {
      const saved = JSON.parse(localStorage.getItem(cartKey) || "[]");
      return Array.isArray(saved) ? saved.filter((item) =>
        item && typeof item.name === "string" && Number.isFinite(Number(item.price)) &&
        Number.isInteger(Number(item.quantity)) && Number(item.quantity) > 0
      ) : [];
    } catch (error) {
      console.error("Could not read the demo shopping bag for checkout.", error);
      message.textContent = "We couldn't load your saved bag. Return to your bag and try again.";
      return [];
    }
  };

  const renderSummary = () => {
    const cart = readCart();
    const subtotal = cart.reduce((total, item) => total + Number(item.price) * Number(item.quantity), 0);
    const shipping = subtotal === 0 || subtotal >= 2500 ? 0 : 99;
    itemsContainer.replaceChildren();
    emptyState.hidden = cart.length > 0;
    layout.hidden = cart.length === 0;

    cart.forEach((item) => {
      const row = document.createElement("div");
      row.className = "checkout-item";
      const title = document.createElement("span");
      title.textContent = `${item.name} × ${item.quantity}`;
      const price = document.createElement("strong");
      price.textContent = money.format(Number(item.price) * Number(item.quantity));
      row.append(title, price);
      itemsContainer.append(row);
    });

    document.querySelector("#checkout-subtotal").textContent = money.format(subtotal);
    document.querySelector("#checkout-shipping").textContent = shipping === 0 ? "Free" : money.format(shipping);
    document.querySelector("#checkout-total").textContent = money.format(subtotal + shipping);
    const count = cart.reduce((total, item) => total + Number(item.quantity), 0);
    countElement.textContent = String(count);
    cartLink.setAttribute("aria-label", `Shopping bag, ${count} ${count === 1 ? "item" : "items"}`);
    return { cart, subtotal, shipping };
  };

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    message.textContent = "";
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    const { cart, subtotal, shipping } = renderSummary();
    if (cart.length === 0) {
      message.textContent = "Your bag is empty. Add an item before placing an order.";
      return;
    }

    const orderId = `RB-${Date.now().toString().slice(-8)}`;
    let orders;
    try {
      orders = JSON.parse(localStorage.getItem(ordersKey) || "[]");
      if (!Array.isArray(orders)) throw new TypeError("Saved demo orders are not a list.");
      orders.push({
        id: orderId,
        items: cart.map((item) => ({ name: item.name, price: Number(item.price), quantity: Number(item.quantity) })),
        subtotal,
        shipping,
        total: subtotal + shipping,
        createdAt: new Date().toISOString()
      });
      localStorage.setItem(ordersKey, JSON.stringify(orders));
      localStorage.removeItem(cartKey);
    } catch (error) {
      console.error("Could not save the demo order.", error);
      message.textContent = "Your browser couldn't save this demo order. Your bag has not been cleared.";
      return;
    }

    layout.hidden = true;
    emptyState.hidden = true;
    success.hidden = false;
    success.textContent = `Demo order ${orderId} placed. Nothing was charged and no delivery was requested.`;
    countElement.textContent = "0";
    cartLink.setAttribute("aria-label", "Shopping bag, 0 items");
  });

  renderSummary();
})();
