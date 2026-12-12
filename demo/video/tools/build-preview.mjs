import {readFile,writeFile} from 'node:fs/promises';
import {build} from 'esbuild';
await build({entryPoints:['src/preview.tsx'],bundle:true,outfile:'public/preview.js',platform:'browser',define:{'process.env.NODE_ENV':'"production"'},minify:true});
await writeFile('public/preview.js',(await readFile('public/preview.js','utf8')).split('\n').map(line=>line.trimEnd()).join('\n'));
