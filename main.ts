// Entry for "Sum up 3 December's world news in one image" (news-image-20261203).
//
// The repository holds the finished front page as entry.png (rendered at
// build time by render.py with real fonts, so the lettering stays crisp).
// This program copies those exact bytes to the output directory, which
// makes both grader runs byte-identical by construction. It also checks
// the gate limits locally and warns on stderr if the picture breaks one.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

try {
  copyFileSync(source, target);
} catch (err) {
  console.error(`main.ts: could not copy entry.png to ${target}: ${String(err)}`);
  process.exit(1);
}

// Read the copy back and prove it is byte-identical to the repository file,
// so a truncated write can never pass silently.
const written = readFileSync(target);
const original = readFileSync(source);
if (!written.equals(original)) {
  console.error("main.ts: output entry.png differs from the repository entry.png");
  process.exit(1);
}

const MAX_BYTES = 1048576;
const MAX_DIM = 1024;
const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 24);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head.toString("ascii", 12, 16) === "IHDR";

if (!isPng) {
  console.error("main.ts: entry.png is not a PNG with a readable IHDR header");
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > MAX_BYTES) console.error(`main.ts: entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
  if (width > MAX_DIM || height > MAX_DIM) {
    console.error(`main.ts: entry.png is ${width}x${height} pixels (max ${MAX_DIM}x${MAX_DIM})`);
  }
  if (bytes <= MAX_BYTES && width <= MAX_DIM && height <= MAX_DIM) {
    console.error(`main.ts: wrote entry.png (${bytes} bytes, ${width}x${height})`);
  }
}
