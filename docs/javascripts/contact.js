(() => {
  const dialog = document.getElementById("contact-dialog");
  if (!dialog?.showModal) return;
  const accessKey = "afa404f0-f747-46e9-a018-84c76b9efe3c";
  const form = dialog.querySelector("form");
  const submit = form.querySelector('[type="submit"]');
  const status = dialog.querySelector('[role="status"]');
  const address = dialog.querySelector("a").href;
  const fields = form.querySelector("fieldset");
  if (accessKey) {
    submit.textContent = "Send message";
    form.querySelector("p").textContent = "Web3Forms processes your details and message to deliver them to my inbox.";
  }
  for (const link of document.querySelectorAll('article a[href^="mailto:"]')) {
    if (dialog.contains(link) || link.href !== address) continue;
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (form.hidden) {
        form.hidden = false;
        status.textContent = "";
      }
      dialog.showModal();
    });
  }
  dialog.querySelectorAll("[data-dismiss]").forEach(button =>
    button.addEventListener("click", () => dialog.close()));
  form.addEventListener("input", e => e.target.setCustomValidity(""));
  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (submit.disabled || form.elements.botcheck.checked) return;
    for (const input of form.querySelectorAll("[required]")) {
      if (!input.value.trim()) {
        input.setCustomValidity("Please enter a value.");
        input.reportValidity();
        return;
      }
    }
    const data = new FormData(form);
    if (!accessKey) {
      const body = [data.get("message"), "", data.get("name"), data.get("company"), data.get("email")]
        .filter((value, i) => i !== 3 || value).join("\r\n");
      status.textContent = "Send the draft in your email app. If it doesn’t open, copy your message and email me at the address below.";
      location.href = address + "?subject=" + encodeURIComponent(data.get("subject")) + "&body=" + encodeURIComponent(body);
      return;
    }
    data.set("access_key", accessKey);
    fields.disabled = submit.disabled = true;
    status.textContent = "Sending…";
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch("https://api.web3forms.com/submit", {
        method: "POST", headers: { Accept: "application/json" }, body: data, signal: controller.signal
      });
      if (!response.ok || (await response.json()).success !== true) throw new Error();
      form.reset();
      form.hidden = true;
      status.textContent = "Thank you for reaching out! Your message has been sent successfully.";
      if (dialog.open) status.focus();
    } catch {
      status.textContent = "I couldn’t confirm delivery. Please try again or email me directly using the address below.";
    } finally {
      clearTimeout(timeout);
      fields.disabled = submit.disabled = false;
    }
  });
})();
