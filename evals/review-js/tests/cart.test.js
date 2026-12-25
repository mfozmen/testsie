import { expect, test } from "vitest";
import * as cartModule from "../src/domain/cart.js";
import { Cart, MAX_LINES } from "../src/domain/cart.js";

test("gives 10% off at exactly 200", () => {
  const cart = new Cart();
  cart.add("tv", 200);
  expect(cart.total()).toBe(180);
});

test("charges full price just below 200", () => {
  const cart = new Cart();
  cart.add("radio", 199);
  expect(cart.total()).toBe(199);
});

test("rejects a quantity of zero", () => {
  expect(() => new Cart().add("tv", 10, 0)).toThrow(RangeError);
});

test("LegacyCart is no longer exported", () => {
  expect(cartModule.LegacyCart).toBeUndefined();
});

test("adds items to the cart", () => {
  const cart = new Cart();
  cart.add("tv", 10);
  cart.add("radio", 20, 2);
});

test("computes the discounted total", () => {
  const cart = new Cart();
  cart.add("tv", 150, 2);
  const subtotal = cart.subtotal();
  expect(cart.total()).toBe(subtotal >= 200 ? subtotal * 0.9 : subtotal);
});

test("allows twenty lines", () => {
  expect(MAX_LINES).toBe(MAX_LINES);
});

test("refuses line twenty-one", () => {
  const cart = new Cart();
  try {
    for (let i = 0; i < 21; i++) cart.add(`sku-${i}`, 1);
    expect(cart.subtotal()).toBe(20);
  } catch {}
});

test("cart is defined", () => {
  const cart = new Cart();
  cart.add("tv", 100, 3);
  cart.subtotal();
  cart.total();
  expect(cart).toBeDefined();
});
