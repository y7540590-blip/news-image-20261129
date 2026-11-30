// Entry point for the news-image-20261129 submission.
//
// The front page for 29 November 2026 is drawn by draw_front_page.py
// and committed next to this file as entry.png. This program's only
// job is to carry those exact bytes to wherever the runner wants the
// output: the directory in MAKEFUN_OUTPUT_DIR, or /output when that
// variable is absent. The file must arrive there named entry.png,
// byte for byte the same, on every run.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

// The image sits beside this module, so resolve its path from the
// module's own location instead of trusting the working directory.
const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = resolve(here, 'entry.png');

// Load the whole picture; at under a megabyte it fits in memory
// easily, and holding the bytes lets the program check its own copy
// afterwards. Say plainly what is wrong if the file is missing,
// instead of failing with a bare filesystem error.
let picture: Buffer;
try {
  picture = readFileSync(sourcePath);
} catch {
  console.error(`entry.png is missing from ${sourcePath}.`);
  console.error('The image must be committed beside main.ts.');
  process.exit(1);
}

// Choose the output directory, create it if needed, and write the
// image there under its fixed name.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const targetPath = resolve(outDir, 'entry.png');
writeFileSync(targetPath, picture);

// Prove the copy landed intact: read it back and compare every byte,
// not just the length, so a short or damaged write can never pass
// unnoticed.
const landed = readFileSync(targetPath);
if (!landed.equals(picture)) {
  throw new Error(
    `entry.png copy is not identical: ${landed.length} of ${picture.length} bytes written`,
  );
}

console.log(`entry.png delivered to ${targetPath} (${picture.length} bytes)`);
