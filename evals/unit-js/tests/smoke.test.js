import { expect, test } from "vitest";
import { shippingPrice } from "../src/shipping.js";

test("ships within Turkey for 5", () => {
  expect(shippingPrice(40, "TR")).toBe(5);
});
