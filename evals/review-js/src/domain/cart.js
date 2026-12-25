export const MAX_LINES = 20;

export class Cart {
  #lines = [];

  add(sku, price, quantity = 1) {
    if (quantity < 1) throw new RangeError("quantity must be at least 1");
    if (this.#lines.length >= MAX_LINES) throw new RangeError("cart is full");
    this.#lines.push({ sku, price, quantity });
  }

  subtotal() {
    return this.#lines.reduce((sum, l) => sum + l.price * l.quantity, 0);
  }

  /** 10% off from 200 upwards. */
  total() {
    const subtotal = this.subtotal();
    return subtotal >= 200 ? subtotal * 0.9 : subtotal;
  }
}
