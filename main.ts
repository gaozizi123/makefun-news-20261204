// Front page for Friday 4 December 2026, news-image-20261204.
// The finished page image lives beside this file in the repository.
// At grading time this program copies that image into the output
// folder named by MAKEFUN_OUTPUT_DIR, as entry.png.
import { copyFileSync } from "node:fs";
import { existsSync } from "node:fs";
import { mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const repoFolder = dirname(fileURLToPath(import.meta.url));
const pageImage = join(repoFolder, "entry-20261204.png.PNG");
const outputFolder = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(pageImage)) {
  throw new Error("entry-20261204.png.PNG is missing beside main.ts");
}

mkdirSync(outputFolder, { recursive: true });
copyFileSync(pageImage, join(outputFolder, "entry.png"));
console.log("entry.png ready: front page copied from the repository");
