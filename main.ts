// THE WORLD TODAY — Saturday, 5 December 2026
// Entry for the make.fun bounty "news-image-20261205".
// Copies the pre-built newspaper image (entry.png, 1024x1024 JPEG, < 1 MiB)
// into $MAKEFUN_OUTPUT_DIR/entry.png, deterministically.
//
// Verification performed before copying:
//   - JPEG magic bytes (FF D8 FF)
//   - image dimensions read from the JPEG SOF header (must be 1024x1024)
//   - file size under 1 MiB
//   - SHA-256 of the written copy matches the source byte for byte
//
// The output directory itself is never deleted; only the previous
// entry.png inside it is replaced. Two runs write identical bytes.

import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576; // 1 MiB
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function jpegDimensions(buf: Buffer): { width: number; height: number } {
  // Walk JPEG markers starting after the SOI marker (FF D8).
  let off = 2;
  while (off + 9 < buf.length) {
    if (buf[off] !== 0xff) {
      throw new Error("invalid JPEG: expected marker prefix 0xFF");
    }
    const marker = buf[off + 1];
    // Standalone markers: SOI, TEM, RSTn — no length field.
    if (marker === 0xd8 || marker === 0x01 || (marker >= 0xd0 && marker <= 0xd7)) {
      off += 2;
      continue;
    }
    const segmentLength = buf.readUInt16BE(off + 2);
    if (marker === 0xc0 || marker === 0xc2) {
      // SOF0 / SOF2: precision (1), height (2), width (2).
      const height = buf.readUInt16BE(off + 5);
      const width = buf.readUInt16BE(off + 7);
      return { width, height };
    }
    if (marker === 0xda) {
      // Start of scan: compressed data follows, SOF must precede it.
      break;
    }
    off += 2 + segmentLength;
  }
  throw new Error("invalid JPEG: SOF marker not found");
}

function main(): void {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR;
  if (!outDir) {
    console.error("MAKEFUN_OUTPUT_DIR is not set");
    process.exit(1);
  }

  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");

  const data = readFileSync(source);

  // 1. JPEG magic bytes.
  if (data.length < 3 || data[0] !== 0xff || data[1] !== 0xd8 || data[2] !== 0xff) {
    throw new Error("entry.png is not a JPEG (bad magic bytes)");
  }

  // 2. Size under 1 MiB.
  if (data.length >= MAX_BYTES) {
    throw new Error(`entry.png is ${data.length} bytes, must be under 1 MiB`);
  }

  // 3. Dimensions from the JPEG header.
  const { width, height } = jpegDimensions(data);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(`entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`);
  }

  const sha256 = createHash("sha256").update(data).digest("hex");

  // 4. Copy deterministically (never delete the output directory itself).
  mkdirSync(outDir, { recursive: true });
  const dest = join(outDir, "entry.png");
  if (existsSync(dest)) {
    rmSync(dest);
  }
  copyFileSync(source, dest);

  // 5. Verify the copy byte for byte.
  const written = readFileSync(dest);
  const writtenSha = createHash("sha256").update(written).digest("hex");
  if (writtenSha !== sha256) {
    throw new Error("written entry.png does not match the source");
  }

  console.log(`entry.png ${width}x${height} ${data.length} bytes sha256=${sha256}`);
}

main();
