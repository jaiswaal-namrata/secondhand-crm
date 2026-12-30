(() => {
  const navToggle = document.querySelector(".nav-toggle");
  const navContent = document.querySelector(".nav-content");
  const cartCount = document.querySelector(".cart-count");
  const cartLink = document.querySelector(".cart-link");
  const toast = document.querySelector(".toast-message");
  const storageKey = "reboot-demo-cart";
  let toastTimer;

  const readCart = () => {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey) || "[]");
      return Array.isArray(saved) ? saved : [];
    } catch (error) {
      console.warn("Could not read the demo shopping bag.", error);
      return [];
    }
  };

  const updateCartCount = () => {
    const count = readCart().reduce((total, item) => total + item.quantity, 0);
    cartCount.textContent = String(count);
    cartLink.setAttribute("aria-label", `Shopping bag, ${count} ${count === 1 ? "item" : "items"}`);
  };

  const showToast = (message) => {
    toast.textContent = message;
    toast.classList.add("is-visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toast.classList.remove("is-visible"), 2400);
  };

  navToggle.addEventListener("click", () => {
    const isOpen = navContent.classList.toggle("is-open");
    navToggle.setAttribute("aria-expanded", String(isOpen));
    navToggle.setAttribute("aria-label", isOpen ? "Close navigation" : "Open navigation");
    navToggle.innerHTML = `<i class="bi ${isOpen ? "bi-x-lg" : "bi-list"}"></i>`;
  });

  navContent.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navContent.classList.remove("is-open");
      navToggle.setAttribute("aria-expanded", "false");
      navToggle.setAttribute("aria-label", "Open navigation");
      navToggle.innerHTML = '<i class="bi bi-list"></i>';
    });
  });

  document.querySelectorAll(".add-button, [data-add-to-cart]").forEach((button) => {
    button.addEventListener("click", () => {
      if (button.dataset.slug && button.closest("form")) {
        return;
      }
      const cart = readCart();
      const existing = cart.find((item) => item.name === button.dataset.product);
      if (existing) {
        existing.quantity += 1;
      } else {
        const image = button.dataset.image || button.closest(".product-card")?.querySelector(".product-image img")?.src || "";
        cart.push({
          name: button.dataset.product,
          price: Number(button.dataset.price),
          quantity: 1,
          image,
          condition: button.dataset.condition || "Good",
          category: button.dataset.category || "Computer accessory"
        });
      }
      try {
        localStorage.setItem(storageKey, JSON.stringify(cart));
      } catch (error) {
        showToast("Your browser couldn't save the demo bag.");
        console.error("Could not save the demo shopping bag.", error);
        return;
      }
      updateCartCount();
      showToast(`${button.dataset.product} added to your bag`);
    });
  });

  document.querySelectorAll(".favorite-button").forEach((button) => {
    button.addEventListener("click", () => {
      const isFavorite = button.classList.toggle("is-favorite");
      button.innerHTML = `<i class="bi ${isFavorite ? "bi-heart-fill" : "bi-heart"}"></i>`;
      button.setAttribute("aria-pressed", String(isFavorite));
      showToast(isFavorite ? "Saved to your favorites" : "Removed from your favorites");
    });
  });

  const newsletterForm = document.querySelector(".newsletter-form");
  if (newsletterForm) {
    newsletterForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const form = event.currentTarget;
      const email = form.elements.email;
      const message = form.querySelector(".newsletter-message");
      if (!email.checkValidity()) {
        email.reportValidity();
        return;
      }
      message.textContent = "You're on the list. Thanks for being here!";
      form.reset();
    });
  }

  updateCartCount();
})();
