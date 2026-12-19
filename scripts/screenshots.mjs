// Capture the README screenshots with Playwright (docs/screenshots/*.png).
// Usage: node scripts/screenshots.mjs
import { chromium } from "@playwright/test";
import { spawn } from "node:child_process";
import { mkdir } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const OUT = path.join(ROOT, "docs", "screenshots");
const PORT = 8123;
const BASE = `http://localhost:${PORT}`;

function startServer() {
  return new Promise((resolve, reject) => {
    const proc = spawn("python", [path.join(ROOT, "scripts", "serve.py"), String(PORT)], {
      cwd: ROOT,
      stdio: ["ignore", "pipe", "pipe"],
    });
    let buf = "";
    const onData = (d) => {
      buf += d.toString();
      if (buf.includes("Serving")) resolve(proc);
    };
    proc.stdout.on("data", onData);
    proc.stderr.on("data", onData);
    proc.on("error", reject);
    setTimeout(() => reject(new Error("server start timeout")), 15000).unref();
  });
}

async function shot(page, selector, file) {
  const target = page.locator(selector).first();
  await target.screenshot({ path: path.join(OUT, file) });
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const server = await startServer();
  let browser;
  try {
    browser = await chromium.launch();
    const context = await browser.newContext({
      viewport: { width: 1440, height: 1000 },
      deviceScaleFactor: 2,
    });
    const page = await context.newPage();
    await page.goto(BASE + "/", { waitUntil: "networkidle" });

    await page.locator("#f01-bitrow [data-index='31']").hover();
    await page.screenshot({ path: path.join(OUT, "hero.png") });

    await page.locator("#f01-hex").fill("0xFFFFCFC7");
    await shot(page, "#f06", "f06-encodings.png");

    await page.locator("#f09-dec").fill("0.1");
    await shot(page, "#f09", "f09-studio.png");
    await shot(page, "#f09-exact", "f09-0.1-inexact.png");

    await shot(page, "#f10", "f10-toyfloats.png");
    await shot(page, ".pitfall-card >> nth=4", "f15-pitfalls.png");
  } finally {
    if (browser) await browser.close();
    server.kill();
  }
}

main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
