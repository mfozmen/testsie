import { expect, test } from "vitest";
import { refund, storageFee } from "../src/fees.js";

test("refunds the full price on day 14", () => {
  expect(refund(30, 14)).toBe(30);
});

test("refunds nothing on day 15", () => {
  expect(refund(30, 15)).toBe(0);
});

test("charges 2 for each day after the free ones", () => {
  expect(storageFee(5)).toBe(4);
});
