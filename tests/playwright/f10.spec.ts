import { test, expect } from "@playwright/test";

test("F-10 8-bit 0x0B decodes", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f10-hex").fill("0x0B");
  await expect(page.locator("#f10-decomp tbody tr").filter({ hasText: "V (decimal)" })).toContainText("0.021484375");
});

test("F-10 6-bit 0x10 decodes to 2.0", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f10-sel").selectOption("6-bit");
  await page.locator("#f10-hex").fill("0x10");
  await expect(page.locator("#f10-decomp tbody tr").filter({ hasText: "V (decimal)" })).toContainText("2");
});
