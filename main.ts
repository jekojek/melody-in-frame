// Entry point for melody-in-frame.
//
// Copies the finished "Your Melody" card (entry.png, sitting next to
// this file) into the grader's output directory as /output/entry.png
// and verifies the copy byte-for-byte, so the two runs the grader
// does are identical. Standard library only, no network, no arguments.
import * as fs from "node:fs";
import * as path from "node:path";

const here = path.dirname(process.argv[1]);
const source = path.join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = path.join(outDir, "entry.png");

const original = fs.readFileSync(source);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(target, original);

const written = fs.readFileSync(target);
if (!written.equals(original)) {
  console.error(`mismatch: ${target} differs from ${source}`);
  process.exit(1);
}
console.log(`wrote ${target} (${written.length} bytes)`);
