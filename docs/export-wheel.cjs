// Render both README images from the same wheel and illustration as the website.
const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const {chromium} = require("playwright-core");

const root = "https://wheel.test/";
const files = new Set(["index.html", "explorer.css", "explorer.js", "palettes.json",
  "feather.svg", "habitats.svg"]);
const bird = "FP076";
const art = "https://yeehawadvisory.com/plumaplot/assets/" + bird.slice(2) + "-art.webp";

async function render(browser) {
  const page = await browser.newPage({hasTouch: true, deviceScaleFactor: 4, colorScheme: "light"});
  await page.route("**/*", route => {
    const url = route.request().url();
    if (url === art) return route.continue();
    const file = new URL(url).pathname.slice(1);
    if (url.startsWith(root) && files.has(file)) {
      return route.fulfill({path: path.join(__dirname, file)});
    }
    return route.abort();
  });
  await page.goto(root + "index.html#" + bird);
  await page.locator("#art").waitFor();
  const size = await page.evaluate(async () => {
    const scene = new Image();
    scene.src = "habitats.svg";
    await Promise.all([scene.decode(), document.querySelector("#art").decode(), document.fonts.ready]);
    return document.querySelector("#wheel").viewBox.baseVal.width;
  });
  assert.equal(await page.locator("#art").getAttribute("data-bird"), bird);
  const rows = JSON.parse(fs.readFileSync(path.join(__dirname, "palettes.json"), "utf8"));
  assert.deepEqual(await page.locator("#labels text").allTextContents(), rows.map(r => r.id));
  assert.equal(await page.locator("#labels .current").textContent(), bird);
  await page.setViewportSize({width: size, height: size});
  await page.evaluate(() => document.body.replaceChildren(document.querySelector(".wheel-wrap")));
  await page.addStyleTag({content: `
    :root, body { background: transparent; color-scheme: only light; padding: 0; margin: 0; }
    .wheel-wrap { width: 100vw; margin: 0; border-radius: 50%; background: var(--paper); }
  `});
  const images = [];
  for (const colorScheme of ["light", "dark"]) {
    await page.emulateMedia({colorScheme});
    const png = await page.screenshot({omitBackground: true, animations: "disabled"});
    images.push([colorScheme === "dark" ? "wheel-dark.png" : "wheel.png", png]);
  }
  for (const [file, png] of images) fs.writeFileSync(path.join(__dirname, file), png);

  const tracked = [...files, "export-wheel.cjs", ...images.map(([file]) => file)];
  const sums = tracked.sort().map(file => {
    const data = fs.readFileSync(path.join(__dirname, file));
    const input = file.endsWith(".png") ? data : data.toString("utf8").replaceAll("\r\n", "\n");
    return createHash("sha256").update(input).digest("hex") + "  " + file;
  });
  fs.writeFileSync(path.join(__dirname, "wheel.sha256"), sums.join("\n") + "\n");
}

async function main() {
  const browser = await chromium.launch({channel: "chrome"});
  try {
    await render(browser);
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
