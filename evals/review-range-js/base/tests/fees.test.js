import { expect, test } from "vitest";
import { refund } from "../src/fees.js";

test("refunds the full price on day 14", () => {
  expect(refund(30, 14)).toBe(30);
});

test("refunds nothing on day 15", () => {
  expect(refund(30, 15)).toBe(0);
});
