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
let announcing, drag, imageTimer;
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

function drawWheel() {
  const step = 2 * Math.PI / birds.length;
  const spokes = byId("spokes");
  birds.forEach((bird, i) => {
    const start = step * (i + 0.024);
    const end = step * (i + 0.976);
    const spoke = document.createElementNS("http://www.w3.org/2000/svg", "g");
    spoke.dataset.id = bird.id;
    bird.colors.forEach((color, k) => {
      const inner = 102 + 27 * k;
      shape(spoke, band(start, end, inner, inner + 26.55), color);
    });
    shape(spoke, band(start, end, 295, 306), bird.colors[bird.rim]);
    spokes.append(spoke);
  });
  const marker = byId("marker");
  const outline = band(-step / 2, step / 2, 100, 308);
  shape(marker, outline, "none", "#fff", 6);
  shape(marker, outline, "none", "#14273a", 2.75);
  shape(marker, "M0 -310 L-10 -325 H10Z", "#14273a");
  wheel.setAttribute("aria-valuemax", birds.length);
  byId("total").textContent = birds.length;
}

function updateBird(bird) {
  const [spanish, english] = bird.names;
  byId("code").textContent = bird.id;
  byId("bird").textContent = english;
  byId("spanish").textContent = spanish;
  byId("scientific").textContent = bird.species;
  byId("argument").textContent = '"' + bird.id + '"';
  byId("guide").href = byId("illustration").href = pluma + "#" + bird.id;
  byId("illustration").setAttribute("aria-label", "View " + english + " in Pluma");
  document.title = english + " · " + bird.id + " · PlumaPlot";
  credit(bird.id);
  const img = byId("art");
  img.hidden = true;
  byId("missing").hidden = true;
  clearTimeout(imageTimer);
  // Load only the bird the reader settles on while dragging.
  imageTimer = setTimeout(() => {
    const src = pluma + "assets/" + bird.id.slice(2) + "-art.webp";
    img.alt = english;
    img.onload = () => {
      if (birds[selected] === bird && img.src === src) img.hidden = false;
    };
    img.onerror = () => {
      if (birds[selected] === bird && img.src === src) byId("missing").hidden = false;
    };
    img.src = src;
  }, drag !== undefined ? 100 : 0);
}

function select(index) {
  const i = (index + birds.length) % birds.length;
  if (i === selected) return;
  selected = i;
  const bird = birds[i];
  const rotation = 360 * (i + 0.5) / birds.length;
  byId("marker").setAttribute("transform", "rotate(" + rotation + ")");
  wheel.setAttribute("aria-valuenow", i + 1);
  wheel.setAttribute("aria-valuetext", bird.id + ", " + bird.names[1] + ", " + bird.names[0]);
  updateBird(bird);
  const chips = bird.colors.map(hex => {
    const button = element("button");
    button.className = "chip";
    button.setAttribute("aria-label", "Copy " + hex);
    button.title = "Copy " + hex;
    const sample = element("span");
    sample.style.backgroundColor = hex;
    button.append(sample, hex);
    button.addEventListener("click", () => copy(hex, "Copied " + hex));
    return button;
  });
  byId("swatches").replaceChildren(...chips);
  if (drag === undefined) remember();
}

function remember() {
  const hash = "#" + birds[selected].id;
  if (location.hash !== hash) history.replaceState(null, "", hash);
}

function fromLink() {
  const hash = location.hash.slice(1).toUpperCase();
  const index = birds.findIndex(b => b.id === hash);
  select(index >= 0 ? index : birds.findIndex(b => b.id === "FP076"));
  if (hash && index < 0) announce("Unknown ID. Showing " + birds[selected].id);
  remember();
}

function pointToSpoke(event) {
  const rect = wheel.getBoundingClientRect();
  const x = event.clientX - rect.left - rect.width / 2;
  const y = event.clientY - rect.top - rect.height / 2;
  if (Math.hypot(x, y) < rect.width * 0.147) return;
  const turn = Math.atan2(x, -y) / (2 * Math.PI);
  select(Math.floor(turn * birds.length));
}

function bindWheel() {
  byId("prev").onclick = () => select(selected - 1);
  byId("next").onclick = () => select(selected + 1);
  wheel.addEventListener("keydown", e => {
    const destination = {
      ArrowLeft: selected - 1, ArrowDown: selected - 1,
      ArrowRight: selected + 1, ArrowUp: selected + 1,
      Home: 0, End: birds.length - 1
    }[e.key];
    if (destination === undefined) return;
    e.preventDefault();
    select(destination);
  });
  wheel.addEventListener("pointerdown", e => {
    if (e.button !== 0 || !e.isPrimary) return;
    wheel.focus({preventScroll: true});
    drag = e.pointerId;
    wheel.setPointerCapture(drag);
    pointToSpoke(e);
  });
  wheel.addEventListener("pointermove", e => {
    if (e.pointerId === drag) pointToSpoke(e);
  });
  wheel.addEventListener("lostpointercapture", e => {
    if (e.pointerId !== drag) return;
    drag = undefined;
    remember();
  });
  window.addEventListener("hashchange", fromLink);
  byId("copy-colors").onclick = () => copy(birds[selected].colors.join(", "), "Copied seven colors");
  byId("copy-code").onclick = () => copy(document.querySelector("pre code").textContent, "Copied Python code");
  byId("share").onclick = () => copy(location.href, "Copied link to " + birds[selected].id);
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
  byId("loading").hidden = true;
  byId("explorer").hidden = false;
}

start().catch(() => {
  byId("loading").querySelector("p").textContent = "The color wheel could not load. Refresh the page or use the catalog below.";
});
