// SPDX-License-Identifier: MIT
// Hand in the finished robot-bread picture for the make.fun bounty
// "One Image: A Friendly Robot Trying to Bake Bread".
// Node standard library only. The output folder may be a mount point on
// the scoring machine, so it is created if needed and the picture is
// overwritten in place; the folder itself is never removed.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const LIMIT = 1024 * 1024; // the gate: entry.png at most 1 MiB

const here = fileURLToPath(new URL(".", import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(here, "entry.png");
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`entry.png is missing beside main.ts: ${source}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const size = statSync(target).size;
if (size === 0 || size > LIMIT) {
  console.error(`entry.png is ${size} bytes; the gate wants 1..${LIMIT}.`);
  process.exit(1);
}
if (!readFileSync(source).equals(readFileSync(target))) {
  console.error("the copied entry.png differs from the source picture.");
  process.exit(1);
}
console.log(`wrote ${target} (${size} bytes)`);
