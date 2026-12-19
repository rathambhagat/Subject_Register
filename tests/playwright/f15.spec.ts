import { test, expect } from "@playwright/test";

test("F-15 all 5 pitfall cards render", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator(".pitfall-card")).toHaveCount(5);
});

test("F-15 card 2 (-1 < 0U) shows false", async ({ page }) => {
  await page.goto("/");
  const card2 = page.locator(".pitfall-card").nth(1);
  await expect(card2).toContainText("false");
});

test("F-15 card 5 (3.14+1e20-1e20) shows 0.0", async ({ page }) => {
  await page.goto("/");
  const card5 = page.locator(".pitfall-card").nth(4);
  await expect(card5).toContainText("0.0");
});
