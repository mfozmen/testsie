/** Refund for a returned parcel: the full price within 14 days, nothing later. */
export function refund(price, days) {
  return days <= 14 ? price : 0;
}

/**
 * Fee for a parcel picked up late.
 * The first 3 days are free, then 2 per day. Never more than 20.
 */
export function storageFee(days) {
  if (days <= 3) return 0;
  const fee = (days - 3) * 2;
  if (fee < 0) {
    return 0;
  }
  return Math.min(fee, 20);
}
