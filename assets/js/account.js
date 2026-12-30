(() => {
  const customersKey = "reboot-demo-customers";
  const message = document.querySelector("#account-message");
  const loginForm = document.querySelector("#customer-login-form");
  const registerForm = document.querySelector("#customer-register-form");

  const readCustomers = () => {
    try {
      const saved = JSON.parse(localStorage.getItem(customersKey) || "[]");
      if (!Array.isArray(saved)) throw new TypeError("Saved demo customer profiles are not a list.");
      return saved;
    } catch (error) {
      console.error("Could not read demo customer profiles.", error);
      message.textContent = "Saved demo profiles could not be read in this browser.";
      return null;
    }
  };

  if (registerForm) {
    const password = registerForm.elements.password;
    const confirmPassword = registerForm.elements.confirmPassword;
    const validatePasswordMatch = () => {
      confirmPassword.setCustomValidity(
        confirmPassword.value && confirmPassword.value !== password.value
          ? "Passwords do not match."
          : ""
      );
    };
    password.addEventListener("input", validatePasswordMatch);
    confirmPassword.addEventListener("input", validatePasswordMatch);

    registerForm.addEventListener("submit", (event) => {
      event.preventDefault();
      message.textContent = "";
      if (!registerForm.checkValidity()) {
        registerForm.reportValidity();
        return;
      }

      const formData = new FormData(registerForm);
      const submittedPassword = String(formData.get("password"));
      if (submittedPassword !== String(formData.get("confirmPassword"))) {
        message.textContent = "Those passwords don't match. Please check and try again.";
        return;
      }

      const customers = readCustomers();
      if (!customers) return;
      const email = String(formData.get("email")).trim().toLowerCase();
      if (customers.some((customer) => customer.email === email)) {
        message.textContent = "A demo profile already uses this email. Try signing in instead.";
        return;
      }

      customers.push({
        name: String(formData.get("name")).trim(),
        email,
        createdAt: new Date().toISOString()
      });
      try {
        localStorage.setItem(customersKey, JSON.stringify(customers));
      } catch (error) {
        console.error("Could not save the demo customer profile.", error);
        message.textContent = "Your browser couldn't save this demo profile.";
        return;
      }
      registerForm.reset();
      message.textContent = "Demo customer profile created. You can now sign in.";
    });
  }

  if (loginForm) {
    loginForm.addEventListener("submit", (event) => {
      event.preventDefault();
      message.textContent = "";
      if (!loginForm.checkValidity()) {
        loginForm.reportValidity();
        return;
      }

      const customers = readCustomers();
      if (!customers) return;
      const email = String(new FormData(loginForm).get("email")).trim().toLowerCase();
      const customer = customers.find((profile) => profile.email === email);
      if (!customer) {
        message.textContent = "No demo profile was found for this email. Create a customer account first.";
        return;
      }
      try {
        sessionStorage.setItem("reboot-demo-customer", JSON.stringify({ name: customer.name, email: customer.email }));
      } catch (error) {
        console.error("Could not start the demo customer session.", error);
        message.textContent = "Your browser couldn't start this demo session.";
        return;
      }
      message.textContent = `Signed in for this demo as ${customer.name}. No password was stored or verified.`;
    });

    const forgotPassword = document.querySelector("#forgot-password");
    forgotPassword.addEventListener("click", () => {
      message.textContent = "";
      const email = loginForm.elements.email;
      if (!email.checkValidity()) {
        email.reportValidity();
        return;
      }
      message.textContent = "Frontend demo: password recovery is not connected to a real account service.";
    });
  }

  document.querySelectorAll(".password-toggle").forEach((button) => {
    button.addEventListener("click", () => {
      const input = document.getElementById(button.dataset.passwordTarget);
      const isVisible = input.type === "text";
      input.type = isVisible ? "password" : "text";
      button.setAttribute("aria-label", isVisible ? "Show password" : "Hide password");
      button.setAttribute("aria-pressed", String(!isVisible));
      button.innerHTML = `<i class="bi ${isVisible ? "bi-eye" : "bi-eye-slash"}"></i>`;
      input.focus();
    });
  });
})();
