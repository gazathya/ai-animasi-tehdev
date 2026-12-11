// Render maskot-teh-developer.html -> MP4 (frame demi frame, 9:16)
// Pakai:  node render.mjs --out episode1.mp4
// Opsi:   --html file.html  --w 1080 --h 1920  --fps 30|60  --seconds 18  --audio vo.mp3
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const a = process.argv.slice(2);
const opt = (n, d) => { const i = a.indexOf('--' + n); return i >= 0 ? a[i + 1] : d; };
const html = path.resolve(opt('html', 'maskot-teh-developer.html'));
const out = opt('out', 'teh-dev.mp4');
const W = +opt('w', 1080), H = +opt('h', 1920), FPS = +opt('fps', 30);
const audio = opt('audio', null);
const sub = Math.round(60 / FPS); // animasi dihitung 60 langkah/detik

const browser = await chromium.launch({ args: ['--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
page.on('pageerror', e => console.error('Error di halaman:', e.message));
await page.goto(pathToFileURL(html).href + '?render', { waitUntil: 'networkidle' });
await page.waitForFunction(() => window.__step && logo.complete && icon.complete);
await page.evaluate(() => document.fonts.ready);

const secs = +opt('seconds', await page.evaluate(() => window.__duration));
const total = Math.round(secs * FPS);
console.log(`Render ${total} frame (${secs}s, ${W}x${H}, ${FPS}fps)`);

const args = ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-'];
if (audio) args.push('-i', path.resolve(audio));
args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'medium');
if (audio) args.push('-c:a', 'aac', '-b:a', '192k');
args.push('-movflags', '+faststart', out);
const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });

for (let i = 0; i < total; i++) {
  await page.evaluate(n => { for (let k = 0; k < n; k++) window.__step(1 / 60); }, sub);
  const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % 15 === 0) process.stdout.write(`\rFrame ${i}/${total}`);
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
await browser.close();
console.log('\nSelesai:', out);
