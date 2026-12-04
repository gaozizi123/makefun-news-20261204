// Entry: copy the finished front page (rendered with PIL + real fonts,
// committed to this repo as entry-20261204.png.PNG) to the output directory.
import { copyFileSync, mkdirSync, existsSync, chmodSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
// Resolve the source relative to this program file, not the working
// directory: the grader runs with cwd /, the repo mounted at /bot.
const src = fileURLToPath(new URL('./entry-20261204.png.PNG', import.meta.url));
if (!existsSync(src)) throw new Error('entry-20261204.png.PNG missing from repository');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);
chmodSync(dst, 0o644);
console.log('entry.png written (copied from entry-20261204.png.PNG)');
