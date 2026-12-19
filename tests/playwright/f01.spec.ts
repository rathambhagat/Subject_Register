import { test, expect } from "@playwright/test";

test("F-01 renders the default subject 0x00003039", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("#f01-hex")).toHaveValue("0x00003039");
});

test("F-01 typing -12345 into decimal updates hex to 0xFFFFCFC7", async ({ page }) => {
  await page.goto("/");
  const dec = page.locator("#f01-dec");
  await dec.fill("-12345");
  await expect(page.locator("#f01-hex")).toHaveValue("0xFFFFCFC7");
  await expect(page.locator("#f01-bin")).toHaveValue("1111 1111 1111 1111 1100 1111 1100 0111");
});

test("F-01 powers-of-2 strip renders 32 rows", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("#f01 .pow-table tbody tr")).toHaveCount(32);
});

test("F-01 clicking a nibble highlights its 4 bits in F-06 bit row", async ({ page }) => {
  await page.goto("/");
  // click bit index 31 (sign bit / MSB) in the F-01 bit row
  await page.locator('#f01-bitrow [data-index="31"]').click();
  await expect(page.locator('#f06-bitrow [data-index="31"]')).toHaveClass(/focused/);
  // a non-adjacent bit should not be focused
  await expect(page.locator('#f06-bitrow [data-index="0"]')).not.toHaveClass(/focused/);
});
