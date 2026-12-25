import { expect, test } from "vitest";
import { assertEmail } from "../src/domain/email.js";

test("accepts a valid address", () => {
  expect(() => assertEmail("ada@example.com")).not.toThrow();
});

test("rejects an address without a domain", () => {
  expect(() => assertEmail("ada@")).toThrow(TypeError);
});
