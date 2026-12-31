"use strict";

const byId = id => document.getElementById(id);
const wheel = byId("wheel");
const query = byId("query");
const results = byId("results");
const pluma = "https://yeehawadvisory.com/plumaplot/";
const sources = {
  FP064: {
    label: "Flight pose adapted with AI from a photo by ",
    authors: [["Morten Ross", "https://www.inaturalist.org/photos/111325194"]],
    license: "CC BY 4.0", url: "https://creativecommons.org/licenses/by/4.0/"
  },
  FP071: {
    label: "AI illustration adapted from a photo by ",
    authors: [["JeffreyGammon", "https://commons.wikimedia.org/wiki/File:American_Flamingo_JG.jpg"]],
    license: "CC BY 4.0", url: "https://creativecommons.org/licenses/by/4.0/"
  },
  FP076: {
    label: "AI illustration adapted from photos by ",
    authors: [
      ["Avargasc1", "https://commons.wikimedia.org/wiki/File:Barranquero_Andino.jpg"],
      ["Juan Camilo Losada Arias", "https://commons.wikimedia.org/wiki/File:Barranuero_Momotus_aequatorialis_2019-04-16.jpg"]
    ],
    license: "CC BY-SA 4.0", url: "https://creativecommons.org/licenses/by-sa/4.0/"
  }
};

let birds, byNumber, selected = -1;
let announcing, drag, pinned = false;
const exact = new Map();

function element(tag, text) {
  const item = document.createElement(tag);
  if (text) item.textContent = text;
  return item;
}

function link(label, url) {
  const item = element("a", label);
  item.href = url;
  return item;
}

function credit(id) {
  const box = byId("credit");
  const source = sources[id];
  box.replaceChildren();
  if (!source) {
    box.append("AI illustration · Art direction by Federico Rubiano");
    return;
  }
  box.append(source.label);
  source.authors.forEach(([name, href], i) => {
    if (i) box.append(" and ");
    box.append(link(name, href));
  });
  box.append(" · ", link(source.license, source.url));
}

function announce(text) {
  clearTimeout(announcing);
  byId("notice").textContent = text;
  announcing = setTimeout(() => { byId("notice").textContent = ""; }, 1800);
}

async function copy(text, feedback) {
  try {
    await navigator.clipboard.writeText(text);
    announce(feedback);
  } catch {
    const box = byId("manual");
    const input = box.querySelector("textarea");
    input.value = text;
    box.showModal();
    input.select();
  }
}

// The CSV starts at 12 o’clock. Each spoke has equal angular width.
function point(angle, radius) {
  const x = Math.sin(angle) * radius;
  const y = -Math.cos(angle) * radius;
  return x.toFixed(3) + " " + y.toFixed(3);
}

function shape(group, d, fill, stroke, width) {
  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("d", d);
  path.setAttribute("fill", fill);
  if (stroke) {
    path.setAttribute("stroke", stroke);
    path.setAttribute("stroke-width", width);
    path.setAttribute("stroke-linejoin", "round");
  }
  group.append(path);
}

function band(start, end, inner, outer) {
  return "M" + point(start, inner) + "L" + point(start, outer) +
    "A" + outer + " " + outer + " 0 0 1 " + point(end, outer) +
    "L" + point(end, inner) + "A" + inner + " " + inner + " 0 0 0 " + point(start, inner) + "Z";
}

const labels = byId("labels");
const wheelSize = wheel.viewBox.baseVal.width;
const centerRadius = 135;
const firstBand = centerRadius + 2;
const lastBand = 294;

function drawWheel() {
  byId("illustration").style.setProperty("--center-radius", 100 * centerRadius / wheelSize + "%");
  const step = 2 * Math.PI / birds.length;
  const spokes = byId("spokes");
  birds.forEach((bird, i) => {
    const start = step * (i + 0.024);
    const end = step * (i + 0.976);
    const spoke = document.createElementNS("http://www.w3.org/2000/svg", "g");
    spoke.dataset.id = bird.id;
    const bandWidth = (lastBand - firstBand) / bird.colors.length;
    bird.colors.forEach((color, k) => {
      const inner = firstBand + bandWidth * k;
      shape(spoke, band(start, end, inner, inner + bandWidth - 0.4), color);
    });
    shape(spoke, band(start, end, 298, 309), bird.colors[bird.rim]);
    spokes.append(spoke);

    // Read each ID from the left, including on the far side of the wheel.
    const degrees = 360 * (i + 0.5) / birds.length;
    const label = document.createElementNS(wheel.namespaceURI, "text");
    label.textContent = bird.id;
    label.setAttribute("transform",
      "rotate(" + degrees + ") translate(0 -335) rotate(" + (degrees > 180 ? 90 : -90) + ")");
    label.setAttribute("y", "4.25");
    label.setAttribute("textLength", "34");
    label.setAttribute("lengthAdjust", "spacingAndGlyphs");
    labels.append(label);
  });
  const marker = byId("marker");
  const outline = band(-step / 2, step / 2, centerRadius, 311);
  shape(marker, outline, "none", "#fff", 3.5);
  shape(marker, outline, "none", "#14273a", 1.75);
  shape(marker, "M0 -311 L-5 -317 H5Z", "#14273a");
  wheel.setAttribute("aria-valuemax", birds.length);
}

// Share the finished artwork with Pluma. Decode nearby birds before the pointer gets there.
const illustrations = new Map();
const portrait = byId("portrait");
const marker = byId("marker");
const modulo = i => (i + birds.length) % birds.length;
let loading = 0;
let warming = false;
let linkTimer;

function showIllustration(bird, image) {
  if (bird !== birds[selected]) return;
  const ready = image.complete && image.naturalWidth > 0;
  byId("missing").hidden = ready || !image.complete;
  if (!ready) {
    portrait.replaceChildren();
    return;
  }
  if (!image.style.width) {
    // Keep even a diagonal beak and tail inside the circular opening.
    const w = image.naturalWidth, h = image.naturalHeight;
    const fit = 95 / Math.hypot(w, h);
    image.style.width = (w * fit).toFixed(2) + "%";
    image.style.height = (h * fit).toFixed(2) + "%";
  }
  if (portrait.firstChild !== image) portrait.replaceChildren(image);
}

function illustration(bird, priority) {
  const cached = illustrations.get(bird.id);
  if (cached) {
    if (priority === "high" && !cached.complete) cached.fetchPriority = priority;
    return cached;
  }
  const image = new Image();
  image.id = "art";
  image.dataset.bird = bird.id;
  image.alt = bird.names[1];
  image.referrerPolicy = "no-referrer";
  image.fetchPriority = priority;
  illustrations.set(bird.id, image);
  loading++;
  image.onload = image.onerror = () => {
    loading--;
    if (!image.naturalWidth) illustrations.delete(bird.id);
    showIllustration(bird, image);
    if (image.naturalWidth && image.decode) image.decode().catch(() => {});
    warmIllustrations();
  };
  image.src = pluma + "assets/" + bird.id.slice(2) + "-art.webp";
  return image;
}

const queued = new Set();
function warmIllustrations() {
  if (!warming || document.hidden || illustrations.size === birds.length) return;
  for (let step = 1; loading < 6 && step <= Math.ceil(birds.length / 2); step++) {
    for (const index of [modulo(selected + step), modulo(selected - step)]) {
      const bird = birds[index];
      if (queued.has(bird.id) || illustrations.has(bird.id)) continue;
      queued.add(bird.id);
      illustration(bird, "low");
      if (loading >= 6) return;
    }
  }
}

function beginWarming() {
  if (navigator.connection?.saveData || /(^|-)2g$/.test(navigator.connection?.effectiveType)) return;
  warming = true;
  warmIllustrations();
}

// A shared backdrop for each bird, keyed by permanent catalog ID.
const habitats = {
  forest: [
    1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 24, 25, 30, 33, 40, 41, 42, 43, 44, 45,
    49, 50, 51, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72, 73, 74,
    75, 76, 77, 78, 80, 81, 82, 83, 84, 86, 87, 88, 89, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100,
    101, 102, 103, 104, 105, 106, 107, 108, 111, 112, 113, 114, 115, 116, 117, 118, 121, 122, 124,
    125, 126, 127, 128, 129, 130, 131, 133, 134, 143, 146
  ],
  lake: [135, 136, 137, 138, 150],
  wetland: [28, 32, 34, 35, 71, 119, 120, 123, 139, 140, 141, 148, 149],
  grassland: [13, 14, 19, 20, 21, 22, 23, 26, 27, 29, 31, 36, 37, 38, 46, 47, 52, 79, 85, 90, 109, 110, 132, 142, 147],
  coast: [3, 39, 48, 144, 145]
};
const habitatById = new Map();
for (const [scene, ids] of Object.entries(habitats)) {
  for (const n of ids) habitatById.set("FP" + String(n).padStart(3, "0"), scene);
}

function updateBird(bird) {
  byId("illustration").dataset.habitat = habitatById.get(bird.id) || "forest";
  const [spanish, english] = bird.names;
  byId("code").textContent = bird.id;
  byId("bird").textContent = english;
  byId("spanish").textContent = spanish;
  byId("scientific").textContent = bird.species;
  byId("argument").textContent = '"' + bird.id + '"';
  byId("guide").href = pluma + "#" + bird.id;
  credit(bird.id);
  showIllustration(bird, illustration(bird, "high"));
}

const chips = Array.from({length: 7}, (_, index) => {
  const chip = element("button");
  chip.className = "chip";
  chip.append(element("span"), document.createTextNode(""));
  chip.onclick = () => {
    const hex = birds[selected].colors[index];
    copy(hex, "Copied " + hex);
  };
  byId("swatches").append(chip);
  return chip;
});

function select(index) {
  const i = modulo(index);
  if (i === selected) return;
  if (selected >= 0) labels.children[selected].classList.remove("current");
  selected = i;
  labels.children[i].classList.add("current");
  const bird = birds[i];
  marker.setAttribute("transform", "rotate(" + 360 * (i + 0.5) / birds.length + ")");
  wheel.setAttribute("aria-valuenow", i + 1);
  wheel.setAttribute("aria-valuetext", bird.id + ", " + bird.names[1] + ", " + bird.names[0]);
  updateBird(bird);
  bird.colors.forEach((hex, k) => {
    const chip = chips[k];
    chip.setAttribute("aria-label", "Copy " + hex);
    chip.title = "Copy " + hex;
    chip.firstChild.style.backgroundColor = hex;
    chip.lastChild.nodeValue = hex;
  });
  // Drawing is immediate. Coalesce address-bar changes during a sweep.
  clearTimeout(linkTimer);
  linkTimer = setTimeout(remember, 240);
}

function remember() {
  clearTimeout(linkTimer);
  const bird = birds[selected];
  const hash = "#" + bird.id;
  document.title = bird.names[1] + " · " + bird.id + " · PlumaPlot";
  if (location.hash !== hash) history.replaceState(null, "", hash);
}

function setPinned(value) {
  pinned = value;
  wheel.toggleAttribute("data-pinned", value);
  byId("locked").hidden = !value;
  byId("browsing").hidden = value;
  remember();
}

function fromLink() {
  const hash = location.hash.slice(1).toUpperCase();
  const index = birds.findIndex(b => b.id === hash);
  select(index >= 0 ? index : birds.findIndex(b => b.id === "FP076"));
  setPinned(false);
  if (hash && index < 0) announce("Unknown ID. Showing " + birds[selected].id);
}

function spokeAt(event) {
  const rect = wheel.getBoundingClientRect();
  const x = event.clientX - rect.left - rect.width / 2;
  const y = event.clientY - rect.top - rect.height / 2;
  const radius = Math.hypot(x, y) * wheelSize / rect.width;
  if (radius < centerRadius + 1 || radius > wheelSize / 2) return -1;
  const turn = Math.atan2(x, -y) / (2 * Math.PI);
  return modulo(Math.floor(turn * birds.length));
}

function bindWheel() {
  wheel.addEventListener("keydown", e => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      if (!e.repeat) setPinned(!pinned);
      return;
    }
    const destination = {
      ArrowLeft: selected - 1, ArrowDown: selected - 1,
      ArrowRight: selected + 1, ArrowUp: selected + 1,
      Home: 0, End: birds.length - 1
    }[e.key];
    if (destination === undefined) return;
    e.preventDefault();
    select(destination);
    remember();
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && pinned && e.target !== query && !byId("manual").open) setPinned(false);
  });
  wheel.addEventListener("pointerdown", e => {
    if (e.button !== 0 || !e.isPrimary) return;
    const index = spokeAt(e);
    if (index < 0) return;
    wheel.focus({preventScroll: true});
    drag = {id: e.pointerId, original: selected, unpin: pinned && index === selected};
    wheel.setPointerCapture(e.pointerId);
    select(index);
  });
  wheel.addEventListener("pointermove", e => {
    if (!e.isPrimary || (drag && drag.id !== e.pointerId)) return;
    if (!drag && (pinned || e.pointerType === "touch" || e.buttons)) return;
    const index = spokeAt(e);
    if (index < 0) return;
    if (drag && index !== drag.original) drag.unpin = false;
    select(index);
  });
  wheel.addEventListener("pointerup", e => {
    if (drag?.id !== e.pointerId) return;
    const index = spokeAt(e);
    if (index >= 0) select(index);
    setPinned(!drag.unpin || selected !== drag.original);
    drag = undefined;
  });
  wheel.addEventListener("lostpointercapture", e => {
    if (drag?.id !== e.pointerId) return;
    select(drag.original);
    drag = undefined;
    remember();
  });
  wheel.addEventListener("pointerleave", () => {
    if (!drag) remember();
  });
  wheel.addEventListener("pointerenter", e => {
    if (e.pointerType !== "touch") beginWarming();
  });
  document.addEventListener("visibilitychange", warmIllustrations);
  window.addEventListener("hashchange", fromLink);
  byId("copy-colors").onclick = () => copy(birds[selected].colors.join(", "), "Copied seven colors");
  byId("copy-code").onclick = () => copy(document.querySelector("pre code").textContent, "Copied Python code");
  byId("share").onclick = () => {
    remember();
    copy(location.href, "Copied link to " + birds[selected].id);
  };
  byId("close").onclick = () => byId("manual").close();
}

// Match Python's case- and accent-insensitive names. Shared words only enter search.
function plain(text) {
  return text.toLowerCase().normalize("NFKD").replace(/[^\x00-\x7f]/g, "");
}

function tag(text) {
  const term = plain(text).replace(/[^a-z0-9]/g, "");
  return /^fp\d{1,2}$/.test(term) ? "fp" + term.slice(2).padStart(3, "0") : term;
}

function words(text) {
  return plain(text).replace(/'/g, "").replace(/[^a-z0-9]+/g, " ").trim();
}

function indexBirds() {
  byNumber = [...birds].sort((a, b) => a.id.localeCompare(b.id));
  birds.forEach((bird, index) => {
    bird.position = index;
    const labels = [bird.id, bird.key, bird.species, ...bird.names];
    labels.forEach(name => {
      const key = tag(name);
      if (exact.has(key) && exact.get(key) !== bird) throw Error("Non-unique name");
      exact.set(key, bird);
    });
    bird.words = [...labels, ...bird.search_terms].map(name => " " + words(name));
  });
}

function matches(text) {
  if (!text.trim()) return byNumber;
  const key = tag(text);
  if (!key) return [];
  if (exact.has(key)) return [exact.get(key)];
  const term = " " + words(text);
  return byNumber.filter(bird =>
    bird.words.some(name => name.includes(term) || name.includes(" " + key)) ||
    bird.search_terms.some(name => tag(name) === key) ||
    tag(bird.family).includes(key) ||
    (bird.family === "Trochilidae" && ["colibri", "colibries", "hummingbird", "hummingbirds"].includes(key)) ||
    (" " + words(bird.native_range) + " ").includes(term + " ")
  );
}

let found = [];
let active = -1;

function closeMenu() {
  byId("menu").hidden = true;
  query.setAttribute("aria-expanded", "false");
  query.removeAttribute("aria-activedescendant");
  active = -1;
}

function choose(bird) {
  query.value = "";
  byId("clear").hidden = true;
  closeMenu();
  select(bird.position);
  setPinned(true);
  query.blur();
  wheel.focus({preventScroll: true});
}

function suggest() {
  found = matches(query.value);
  byId("clear").hidden = !query.value;
  byId("count").textContent = found.length
    ? found.length + (found.length === 1 ? " bird" : " birds") + " · English, Spanish or scientific name"
    : "No match. Try a name or an ID such as FP076.";
  const items = found.map(bird => {
    const item = element("div");
    item.setAttribute("role", "option");
    item.setAttribute("aria-selected", "false");
    item.id = "option-" + bird.id;
    const chip = element("i");
    chip.style.backgroundColor = bird.colors[bird.rim];
    const text = element("div");
    const subtitle = element("small");
    const spanish = element("span", bird.names[0]);
    spanish.lang = "es";
    subtitle.append(spanish, " · " + bird.species);
    text.append(element("strong", bird.names[1]), subtitle);
    item.append(chip, text, element("code", bird.id));
    item.addEventListener("click", () => choose(bird));
    return item;
  });
  results.replaceChildren(...items);
  byId("menu").hidden = false;
  query.setAttribute("aria-expanded", "true");
  query.removeAttribute("aria-activedescendant");
  active = -1;
  results.scrollTop = 0;
}

function bindSearch() {
  query.disabled = false;
  query.addEventListener("input", suggest);
  query.addEventListener("focus", suggest);
  query.addEventListener("click", () => { if (byId("menu").hidden) suggest(); });
  byId("clear").onclick = () => {
    query.value = "";
    query.focus();
    suggest();
  };
  query.addEventListener("keydown", e => {
    if (e.isComposing) return;
    if (e.key === "Escape" || e.key === "Tab") return closeMenu();
    if (!["ArrowDown", "ArrowUp", "Enter"].includes(e.key)) return;
    e.preventDefault();
    if (byId("menu").hidden) suggest();
    if (!found.length) return;
    if (e.key === "Enter") {
      if (active >= 0 || found.length === 1) choose(found[Math.max(active, 0)]);
      return;
    }
    if (active !== -1) results.children[active].setAttribute("aria-selected", "false");
    const up = e.key === "ArrowUp";
    active = active < 0 ? (up ? found.length - 1 : 0)
      : (active + (up ? -1 : 1) + found.length) % found.length;
    const item = results.children[active];
    item.setAttribute("aria-selected", "true");
    query.setAttribute("aria-activedescendant", item.id);
    item.scrollIntoView({block: "nearest"});
  });
  document.addEventListener("pointerdown", e => {
    if (!e.target.closest(".search")) closeMenu();
  });
  document.addEventListener("focusin", e => {
    if (!e.target.closest(".search")) closeMenu();
  });
}

async function start() {
  const response = await fetch("palettes.json");
  if (!response.ok) throw Error("Missing catalog");
  birds = await response.json();
  indexBirds();
  drawWheel();
  bindWheel();
  bindSearch();
  fromLink();
  if (matchMedia("(any-hover: hover)").matches) beginWarming();
  byId("loading").hidden = true;
  byId("explorer").hidden = false;
}

start().catch(() => {
  byId("loading").querySelector("p").textContent = "The color wheel could not load. Refresh the page or use the catalog below.";
});
