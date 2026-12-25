import { assertEmail } from "./email.js";

/** Charges the cart, then sends a receipt. No receipt when the charge fails. */
export async function checkout(cart, email, { gateway, mailer }) {
  assertEmail(email);
  const { id } = await gateway.charge(cart.total());
  await mailer.send(email, `Receipt ${id}`);
  return id;
}
