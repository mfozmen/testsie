const RATES = { TR: 5, DE: 12 };

/**
 * Shipping price for an order.
 * Free for orders of 100 or more. Unknown countries pay 20.
 * Express doubles the price.
 */
export function shippingPrice(total, country, express = false) {
  if (typeof total !== "number" || Number.isNaN(total)) throw new TypeError("total must be a number");
  if (total < 0) throw new RangeError("total must not be negative");
  if (total > 100) return 0;

  const rate = RATES[country] ?? 20;
  const price = express ? rate * 2 : rate;
  if (price < 0) {
    return 0;
  }
  return price;
}
