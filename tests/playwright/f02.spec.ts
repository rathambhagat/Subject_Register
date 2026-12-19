import { test, expect } from "@playwright/test";

test("F-02 LE/BE byte strips for 0x00003039", async ({ page }) => {
  await page.goto("/");
  const leRow = page.locator("#f02 [data-endian='LE'] .byte-row .byte");
  const beRow = page.locator("#f02 [data-endian='BE'] .byte-row .byte");
  await expect(leRow).toContainText(["0x39", "0x30", "0x00", "0x00"]);
  await expect(beRow).toContainText(["0x00", "0x00", "0x30", "0x39"]);
});

test("F-02 clicking a byte highlights 4 bits in the bit row", async ({ page }) => {
  await page.goto("/");
  // first LE byte (0x39) is byte index 0
  await page.locator("#f02 [data-endian='LE'] .byte").first().click();
  await expect(page.locator('#f01-bitrow [data-index="0"]')).toHaveClass(/bytehl/);
  await expect(page.locator('#f01-bitrow [data-index="7"]')).toHaveClass(/bytehl/);
  await expect(page.locator('#f01-bitrow [data-index="8"]')).not.toHaveClass(/bytehl/);
});

test("F-02 switching width to 64 renders 8 bytes and does not throw", async ({ page }) => {
  await page.goto("/");
  await page.locator("#f02-width-64").click();
  const leRow = page.locator("#f02 [data-endian='LE'] .byte-row .byte");
  await expect(leRow).toHaveCount(8);
});
