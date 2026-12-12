document.addEventListener("DOMContentLoaded", () => {
  try {
    if (window.Theme && typeof window.Theme.apply === "function") {
      window.Theme.apply(window.Theme.getMode());
    }
  } catch (_) {}
});
