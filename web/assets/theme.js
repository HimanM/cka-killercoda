// Run before loading CSS so a saved preference applies on the first paint.
(() => {
  "use strict";
  const key = "cka-practice-theme";
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  let choice = "auto";
  function apply() {
    const auto = system.matches ? "dark" : "light";
    document.documentElement.dataset.theme = choice === "auto" ? auto : choice;
  }
  function read() {
    try {
      const stored = localStorage.getItem(key);
      choice = stored === "light" || stored === "dark" ? stored : "auto";
    } catch { /* Keep the in-page choice when storage is unavailable. */ }
    apply();
  }
  read();
  if (system.addEventListener) system.addEventListener("change", apply);
  else if (system.addListener) system.addListener(apply);

  function initPicker() {
    const picker = document.querySelector(".theme-picker");
    const toggle = document.getElementById("theme-toggle");
    const group = document.getElementById("theme-options");
    const buttons = Array.from(group.querySelectorAll("button"));
    function update() {
      for (const button of buttons) {
        const selected = button.dataset.choice === choice;
        button.setAttribute("aria-pressed", String(selected));
        if (selected) {
          const label = "Choose theme (" + button.textContent + ")";
          toggle.querySelector("span").textContent = button.textContent;
          toggle.title = label;
          toggle.setAttribute("aria-label", label);
          toggle.firstElementChild.replaceWith(button.firstElementChild.cloneNode(true));
        }
      }
    }
    function open(show) {
      group.hidden = !show;
      toggle.setAttribute("aria-expanded", String(show));
      if (show) group.querySelector('[aria-pressed="true"]').focus();
    }
    toggle.addEventListener("click", () => open(group.hidden));
    for (const button of buttons) {
      button.addEventListener("click", () => {
        choice = button.dataset.choice;
        try { localStorage.setItem(key, choice); } catch { /* This page only. */ }
        apply();
        update();
        open(false);
        toggle.focus();
      });
    }
    picker.addEventListener("keydown", event => {
      if (event.key === "Escape" && !group.hidden) {
        open(false);
        toggle.focus();
      } else if (event.key === "ArrowDown" || event.key === "ArrowUp") {
        event.preventDefault();
        if (group.hidden) return open(true);
        const step = event.key === "ArrowDown" ? 1 : -1;
        buttons[(buttons.indexOf(event.target) + step + buttons.length) % buttons.length].focus();
      }
    });
    function closeOutside(event) {
      if (!group.hidden && !picker.contains(event.target)) open(false);
    }
    document.addEventListener("click", closeOutside);
    document.addEventListener("focusin", closeOutside);
    window.addEventListener("storage", event => {
      if (event.key === key || event.key === null) { read(); update(); }
    });
    window.addEventListener("pageshow", event => {
      if (event.persisted) { read(); update(); }
    });
    update();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initPicker);
  else initPicker();
})();
