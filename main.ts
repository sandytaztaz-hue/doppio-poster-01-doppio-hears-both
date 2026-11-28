import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Copy the bot's POST.json into the output directory, creating it first.
try {
  mkdirSync(outDir, { recursive: true });
  copyFileSync(join(botDir, "POST.json"), join(outDir, "POST.json"));
} catch (err) {
  const detail = err instanceof Error ? err.message : String(err);
  console.error(`doppio-poster: could not copy POST.json from bot dir ${botDir} to ${outDir}: ${detail}`);
  process.exit(1);
}
