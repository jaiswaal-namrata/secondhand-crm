(() => {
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

  const forgotPassword = document.querySelector("#forgot-password");
  const message = document.querySelector("#account-message");
  if (forgotPassword && message) {
    forgotPassword.addEventListener("click", () => {
      message.textContent =
        "Frontend demo: password recovery is not connected to a real account service.";
    });
  }
})();
