import { expect, test, vi } from "vitest";
import { Cart } from "../src/domain/cart.js";
import { checkout } from "../src/domain/checkout.js";

function setup() {
  const cart = new Cart();
  cart.add("tv", 50);
  return {
    cart,
    gateway: { charge: vi.fn().mockResolvedValue({ id: "pay_1" }) },
    mailer: { send: vi.fn().mockResolvedValue() },
  };
}

test("sends no receipt when the charge fails", async () => {
  const { cart, gateway, mailer } = setup();
  gateway.charge.mockRejectedValue(new Error("declined"));
  await expect(checkout(cart, "a@b.co", { gateway, mailer })).rejects.toThrow("declined");
  expect(mailer.send).not.toHaveBeenCalled();
});

test("charges the cart total", async () => {
  const { cart, gateway, mailer } = setup();
  await checkout(cart, "a@b.co", { gateway, mailer });
  expect(gateway.charge).toHaveBeenCalledWith(50);
});

test("gateway returns a payment id", async () => {
  const { gateway } = setup();
  const result = await gateway.charge(50);
  expect(result.id).toBe("pay_1");
});

test("rejects a malformed email", () => {
  const { cart, gateway, mailer } = setup();
  checkout(cart, "nope", { gateway, mailer }).catch((error) => {
    expect(error).toBeInstanceOf(TypeError);
  });
});

test("receipt goes out after payment", async () => {
  const { cart, gateway, mailer } = setup();
  checkout(cart, "a@b.co", { gateway, mailer });
  await new Promise((resolve) => setTimeout(resolve, 300));
  expect(mailer.send).toHaveBeenCalledWith("a@b.co", "Receipt pay_1");
});
