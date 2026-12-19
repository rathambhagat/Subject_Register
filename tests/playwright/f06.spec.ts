import { test, expect } from "@playwright/test";

test("F-06 unsigned/signed readout for 0xFFFFCFC7", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f01-hex").fill("0xFFFFCFC7");
  const readout = page.locator("#f06-readout div");
  await expect(readout).toContainText(["4,294,954,951", "-12,345"]);
});

test("F-06 hovering bit 31 cross-highlights F-06 bit row", async ({ page }) => {
  await page.goto("/");
  await page.locator('#f01-bitrow [data-index="31"]').hover();
  await expect(page.locator('#f06-bitrow [data-index="31"]')).toHaveClass(/focused/);
  await page.locator('#f01-bitrow [data-index="31"]').hover();
});

test("F-06 toggling signed/unsigned does not change the bit row", async ({ page }) => {
  await page.goto("/");
  const bitsBefore = await page.locator("#f01-bitrow .bit.on").count();
  await page.locator("#f06-mode-unsigned").click();
  await page.locator("#f06-mode-signed").click();
  const bitsAfter = await page.locator("#f01-bitrow .bit.on").count();
  expect(bitsAfter).toBe(bitsBefore);
});
