// Copies the entry.png beside this file to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).
// Node 22, standard library only. A plain byte copy, so every run writes identical bytes.

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
