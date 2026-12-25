/** Throws TypeError for an invalid address. Does nothing for a valid one. */
export function assertEmail(value) {
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(value)) throw new TypeError("invalid email");
}
