(() => {
  const adminSessionKey = "reboot-demo-admin";
  const teamKey = "reboot-demo-team";
  const loginForm = document.querySelector("#admin-login-form");
  const teamForm = document.querySelector("#team-account-form");

  if (loginForm) {
    const message = document.querySelector("#admin-login-message");
    loginForm.addEventListener("submit", (event) => {
      event.preventDefault();
      message.textContent = "";
      if (!loginForm.checkValidity()) {
        loginForm.reportValidity();
        return;
      }
      const formData = new FormData(loginForm);
      const email = String(formData.get("email")).trim().toLowerCase();
      const password = String(formData.get("password"));
      if (email !== "admin@secondhandtech.local" || password !== "secondhandtech-demo") {
        message.textContent = "Those demo credentials don't match. Use the details shown above.";
        return;
      }
      try {
        sessionStorage.setItem(adminSessionKey, JSON.stringify({ name: "SecondHand Tech Admin", role: "admin" }));
      } catch (error) {
        console.error("Could not start the demo admin session.", error);
        message.textContent = "Your browser couldn't start this demo session.";
        return;
      }
      window.location.href = "dashboard.html";
    });
  }

  if (teamForm) {
    let session;
    try {
      session = JSON.parse(sessionStorage.getItem(adminSessionKey) || "null");
    } catch (error) {
      console.error("Could not read the demo admin session.", error);
    }
    if (!session || session.role !== "admin") {
      window.location.replace("login.html");
      return;
    }

    const userName = document.querySelector("#admin-user-name");
    const teamList = document.querySelector("#team-account-list");
    const teamCount = document.querySelector("#team-account-count");
    const message = document.querySelector("#team-account-message");
    if (userName) userName.textContent = session.name;

    const readTeam = () => {
      try {
        const saved = JSON.parse(localStorage.getItem(teamKey) || "[]");
        if (!Array.isArray(saved)) throw new TypeError("Saved demo team profiles are not a list.");
        return saved;
      } catch (error) {
        console.error("Could not read demo team profiles.", error);
        message.textContent = "Saved demo team profiles could not be read.";
        return null;
      }
    };

    const renderTeam = () => {
      const team = readTeam();
      if (!team) return;
      teamList.replaceChildren();
      teamCount.textContent = `${team.length} ${team.length === 1 ? "profile" : "profiles"}`;
      if (team.length === 0) {
        const empty = document.createElement("p");
        empty.className = "team-empty";
        empty.textContent = "No demo team profiles added yet.";
        teamList.append(empty);
        return;
      }
      team.forEach((member) => {
        const row = document.createElement("div");
        row.className = "team-account-row";
        const identity = document.createElement("span");
        identity.className = "team-identity";
        const name = document.createElement("strong");
        name.textContent = member.name;
        const email = document.createElement("small");
        email.textContent = member.email;
        identity.append(name, email);
        const role = document.createElement("span");
        role.className = "team-role";
        role.textContent = member.role === "admin" ? "Administrator" : "Staff";
        row.append(identity, role);
        teamList.append(row);
      });
    };

    teamForm.addEventListener("submit", (event) => {
      event.preventDefault();
      message.textContent = "";
      if (!teamForm.checkValidity()) {
        teamForm.reportValidity();
        return;
      }
      const team = readTeam();
      if (!team) return;
      const formData = new FormData(teamForm);
      const email = String(formData.get("email")).trim().toLowerCase();
      if (team.some((member) => member.email === email)) {
        message.textContent = "A demo team profile already uses this email.";
        return;
      }
      team.push({
        name: String(formData.get("name")).trim(),
        email,
        role: String(formData.get("role")),
        createdAt: new Date().toISOString()
      });
      try {
        localStorage.setItem(teamKey, JSON.stringify(team));
      } catch (error) {
        console.error("Could not save the demo team profile.", error);
        message.textContent = "Your browser couldn't save this demo team profile.";
        return;
      }
      teamForm.reset();
      message.textContent = "Demo team profile added. No login credentials were created.";
      renderTeam();
    });

    const signOut = () => {
      sessionStorage.removeItem(adminSessionKey);
      window.location.href = "login.html";
    };
    document.querySelectorAll("#admin-signout, #admin-signout-top").forEach((button) => {
      button.addEventListener("click", signOut);
    });
    renderTeam();
  }
})();
