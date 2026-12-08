const form = document.querySelector(".callback-form");
const emailLink = new URL(document.querySelector(".callback-email").href);
const status = form.querySelector(".callback-status");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const details = new FormData(form);
  const body = [
    "Name: " + details.get("name").trim(),
    "Callback number: " + details.get("phone").trim(),
    "Town or ZIP code: " + details.get("location").trim(),
    "",
    "Job description:",
    details.get("job").trim(),
  ].join("\r\n");
  const subject = encodeURIComponent(emailLink.searchParams.get("subject"));

  status.textContent = "Send the draft from your email app. If the app doesn’t open, you can call 603-851-1880.";
  window.location.href = "mailto:" + emailLink.pathname + "?subject=" + subject + "&body=" + encodeURIComponent(body);
});

form.hidden = false;
