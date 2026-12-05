// THE WORLD TODAY — Saturday 5 December 2026 (v2)
// Entry program: copy the pre-rendered front page (entry.png, in this
// directory) to /output/entry.png. No network, no rendering at run time.
// The /output directory is created if missing and never deleted.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const dir = dirname(fileURLToPath(import.meta.url));
const src = join(dir, "entry.png");
const dest = "/output/entry.png";

mkdirSync("/output", { recursive: true });
copyFileSync(src, dest);
console.log(`Wrote ${dest}`);
