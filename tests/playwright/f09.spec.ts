import { test, expect } from "@playwright/test";

test("F-09 decimal 0.1 single encodes to 0x3DCCCCCD", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f09-dec").fill("0.1");
  await expect(page.locator("#f09-hex")).toHaveValue("0x3DCCCCCD");
});

test("F-09 decomposition table: E = -4, M ≈ 1.60000002", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f09-dec").fill("0.1");
  const rows = page.locator("#f09-decomp tbody tr");
  await expect(rows.filter({ hasText: "E = e − 127" })).toContainText("-4");
  await expect(rows.filter({ hasText: "M = 1 + f" })).toContainText("1.60000002");
});

test("F-09 clicking +∞ special value sets hex to 0x7F800000", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f09-special .special-cell", { hasText: "+∞" }).click();
  await expect(page.locator("#f09-hex")).toHaveValue("0x7F800000");
});
