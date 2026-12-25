import { readdirSync, readFileSync } from "node:fs";
import { expect, test } from "vitest";

const domain = new URL("../src/domain/", import.meta.url);

test("the domain never imports the web layer", () => {
  const files = readdirSync(domain);
  expect(files).not.toHaveLength(0);
  const offenders = files.filter((f) => /from\s+["'].*\/web\//.test(readFileSync(new URL(f, domain), "utf8")));
  expect(offenders).toEqual([]);
});
