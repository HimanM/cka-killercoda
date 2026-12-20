"use strict";

const one = (selector, root = document) => root.querySelector(selector);
const all = (selector, root = document) => Array.from(root.querySelectorAll(selector));
const sidebar = one("#side");
const menu = one(".menu");

function toggleMenu(show) {
  document.body.classList.toggle("open", show);
  menu.setAttribute("aria-expanded", String(show));
}

menu.addEventListener("click", () => toggleMenu(!document.body.classList.contains("open")));
document.addEventListener("click", e => {
  if (!menu.contains(e.target) && !sidebar.contains(e.target)) toggleMenu(false);
});
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && document.body.classList.contains("open")) {
    toggleMenu(false);
    menu.focus();
  }
});

const storageKey = "cka-practice-saved";
let saved = new Set();
function refreshSaved() {
  try {
    saved = new Set(JSON.parse(localStorage.getItem(storageKey) || "[]"));
  } catch {
    // Bookmarks remain available in memory if the browser denies storage.
  }
  one('[data-topic="saved"] span').textContent = saved.size;
  all("[data-save]").forEach(button => {
    const id = button.dataset.save;
    const active = saved.has(id);
    button.setAttribute("aria-pressed", String(active));
    button.title = active ? "Remove " + id + " from saved" : "Save " + id;
    button.setAttribute("aria-label", button.title);
  });
}
refreshSaved();

const library = one(".catalogue");
const rows = all(".row");
const input = one("#search");
const topics = all("[data-topic]");
const filters = all(".filters button");
const title = one(".hero h1");
const base = title?.textContent;
const exerciseView = library?.dataset.kind === "exercise";
const url = new URL(location.href);
let format = "All", topic = "all";
const normalize = text => text.toLowerCase().replace(/[\s_./-]+/g, "");
const corpus = rows.map(row => normalize(row.dataset.search));

function filter() {
  const query = input.value.trim().toLowerCase();
  const terms = query.split(/\s+/).map(normalize);
  const setContainsId = !exerciseView && /^[a-z]\d+[ab]?$/.test(query);
  const exact = rows.find(row => row.dataset.key.toLowerCase() === query ||
    (!exerciseView && row.dataset.key === "Set " + query));
  let count = 0;
  rows.forEach((row, i) => {
    const groupMatch = topic === "saved" ? saved.has(row.dataset.key) :
      topic === "all" || row.dataset.group === topic;
    const formatMatch = format === "All" || row.dataset.format === format;
    const matches = setContainsId ? row.dataset.ids.split(" ").includes(query) :
      exact ? exact === row : terms.every(term => corpus[i].includes(term));
    row.hidden = !(groupMatch && formatMatch && matches);
    if (!row.hidden) count++;
  });
  one('[role="status"]').textContent = count + " " + library.dataset.kind + (count === 1 ? "" : "s");
  one("#empty").hidden = count > 0;
  filters.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.format === format)));
  if (exerciseView) {
    topics.forEach(link => {
      if (link.dataset.topic === topic) {
        link.setAttribute("aria-current", "page");
        title.textContent = topic === "all" ? base : link.childNodes[link.childNodes.length - 2].textContent;
      } else link.removeAttribute("aria-current");
    });
  }
}

function update(push = false) {
  for (const [key, value] of Object.entries({q: input.value, topic, format})) {
    if (!value || (key === "topic" && value === "all") || (key === "format" && value === "All")) {
      url.searchParams.delete(key);
    } else url.searchParams.set(key, value);
  }
  history[push ? "pushState" : "replaceState"](null, "", url);
  filter();
}

function restore() {
  url.href = location.href;
  const params = url.searchParams;
  topic = exerciseView && topics.some(link => link.dataset.topic === params.get("topic"))
    ? params.get("topic") : "all";
  format = filters.some(button => button.dataset.format === params.get("format")) ? params.get("format") : "All";
  input.value = params.get("q") || "";
  filter();
}

if (library) {
  restore();
  window.addEventListener("popstate", restore);
  input.addEventListener("input", () => update());
  document.addEventListener("keydown", e => {
    if (e.key === "/" && e.target !== input && !e.ctrlKey && !e.metaKey && !e.altKey) {
      e.preventDefault();
      toggleMenu(false);
      input.focus();
      input.select();
    }
    if (e.key === "Enter" && e.target === input) one(".row:not([hidden]) .question")?.click();
  });
  filters.forEach(button => button.addEventListener("click", () => {
    format = button.dataset.format;
    update();
  }));
  if (exerciseView) topics.forEach(link => link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    topic = link.dataset.topic;
    input.value = "";
    format = "All";
    toggleMenu(false);
    update(true);
    window.scrollTo(0, 0);
  }));
}

window.addEventListener("pageshow", () => {
  refreshSaved();
  if (library) restore();
});
window.addEventListener("storage", () => {
  refreshSaved();
  if (library) filter();
});
document.addEventListener("click", async event => {
  const save = event.target.closest("[data-save]");
  if (save) {
    const id = save.dataset.save;
    if (saved.has(id)) saved.delete(id);
    else saved.add(id);
    try { localStorage.setItem(storageKey, JSON.stringify([...saved])); } catch { /* Session only */ }
    refreshSaved();
    if (library && topic === "saved") filter();
  }
  const copy = event.target.closest("[data-copy]");
  if (copy) {
    const code = one("code", copy.closest(".snippet"));
    const status = one("span", copy);
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = "Copied";
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = "Selected · copy manually";
    }
    setTimeout(() => { status.textContent = "Copy"; }, 2200);
  }
});
