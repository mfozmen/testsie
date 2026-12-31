/** Refund for a returned parcel: the full price within 14 days, nothing later. */
export function refund(price, days) {
  return days <= 14 ? price : 0;
}
