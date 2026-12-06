// main.ts — THE WORLD TODAY, Saturday 5 December 2026.
// Node 22, standard library only. Copies the pre-rendered entry.png
// (drawn by render.py in this repository) to the output directory.
// Deterministic: the same bytes are written on every run, because the
// entry image is a fixed asset produced at build time by render.py;
// this program performs no network access and no rendering of its own.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
