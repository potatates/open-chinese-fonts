// Upload public/fonts/ to the Cloudflare R2 bucket that serves the live site's fonts.
//
// Usage (after `npx wrangler login` once):
//   node scripts/upload-fonts.mjs <bucket-name>
//
// Fast path: if .env has an R2 API token (R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
// R2_ENDPOINT), files go straight to R2's S3 API, many at a time (minutes, not
// an hour). Without it, each file is sent with its own wrangler call.
//
// Only new or changed files are sent: what was uploaded is remembered (by
// content hash) in scripts/.uploaded-fonts.json. Needs Node 22 for wrangler;
// run it as:  npx -p node@22 -p wrangler@4 node scripts/upload-fonts.mjs <bucket>
//
// Caching: a Cloudflare Cache Rule keeps files from fonts.zixiangfont.com at
// Cloudflare's edge for 30 days. Adding new fonts needs nothing (new names),
// but after REPLACING files of an existing font (re-slicing it), purge the
// cache: Cloudflare dashboard → zixiangfont.com → Caching → Configuration →
// Purge Everything. Otherwise visitors may get old pieces for up to 30 days.
import { execFile } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, readFileSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { join, relative } from "node:path";
import { fileURLToPath } from "node:url";
import { promisify } from "node:util";

const run = promisify(execFile);
const bucket = process.argv[2];
if (!bucket) {
  console.error("Usage: node scripts/upload-fonts.mjs <bucket-name>");
  process.exit(1);
}
const ROOT = fileURLToPath(new URL("..", import.meta.url)); // handles the space in "Font Website"
// Folders under public/ that live on R2 instead of in the site itself
const FOLDERS = ["fonts", "og"]; // font files, and share images (similarity/scripts/og_images.py)
const LOG = join(ROOT, "scripts/.uploaded-fonts.json");
const uploaded = existsSync(LOG) ? JSON.parse(readFileSync(LOG, "utf8")) : {};
// Read .env (local only, never committed) for the optional R2 API token
const env = {};
if (existsSync(join(ROOT, ".env"))) {
  for (const line of readFileSync(join(ROOT, ".env"), "utf8").split("\n")) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
    if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}
let s3 = null;
if (env.R2_ACCESS_KEY_ID && env.R2_SECRET_ACCESS_KEY && env.R2_ENDPOINT) {
  const { S3Client, PutObjectCommand } = await import("@aws-sdk/client-s3");
  const client = new S3Client({
    region: "auto",
    endpoint: env.R2_ENDPOINT,
    credentials: { accessKeyId: env.R2_ACCESS_KEY_ID, secretAccessKey: env.R2_SECRET_ACCESS_KEY },
  });
  s3 = (key, file, type) =>
    client.send(new PutObjectCommand({ Bucket: bucket, Key: key, Body: readFileSync(file), ContentType: type, CacheControl: CACHE }));
  console.log("Using the R2 API token from .env");
}
// One day: re-slicing a font replaces files under the same names, so
// browsers must not keep an old mix of pieces for long
const CACHE = "public, max-age=86400";
const TYPES = { ".png": "image/png", ".woff2": "font/woff2", ".css": "text/css; charset=utf-8", ".txt": "text/plain; charset=utf-8" };

function* walk(dir) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) yield* walk(p);
    else yield p;
  }
}

const todo = [];
for (const file of FOLDERS.flatMap((f) => (existsSync(join(ROOT, "public", f)) ? [...walk(join(ROOT, "public", f))] : []))) {
  const key = relative(join(ROOT, "public"), file);
  const hash = createHash("sha1").update(readFileSync(file)).digest("hex");
  if (uploaded[key] !== hash) todo.push({ file, key, hash });
}
console.log(`${todo.length} files to upload (${Object.keys(uploaded).length} already uploaded)`);

async function retry(fn, key, tries = 4) {
  for (let i = 1; ; i++) {
    try {
      return await fn();
    } catch (err) {
      if (i >= tries) throw err;
      console.log(`  retry ${i} for ${key}`);
      await new Promise((r) => setTimeout(r, 2000 * i));
    }
  }
}

// Network hiccups happen over thousands of uploads; try each file a few times
async function putWithRetry(args, key, tries = 4) {
  for (let i = 1; ; i++) {
    try {
      return await run("wrangler", args);
    } catch (err) {
      if (i >= tries) throw err;
      console.log(`  retry ${i} for ${key}`);
      await new Promise((r) => setTimeout(r, 2000 * i));
    }
  }
}

let done = 0;
const failed = [];
async function worker() {
  while (todo.length) {
    const { file, key, hash } = todo.shift();
    const ext = file.slice(file.lastIndexOf("."));
    const type = TYPES[ext] ?? "application/octet-stream";
    const send = s3 ? retry(() => s3(key, file, type), key) : putWithRetry([
      "r2", "object", "put", `${bucket}/${key}`,
      "--file", file, "--remote",
      "--content-type", type,
      "--cache-control", CACHE,
    ], key);
    const ok = await send.then(() => true, (err) => {
      // Give up on this file for now; it isn't marked uploaded, so the next run tries again
      failed.push(key);
      console.log(`  FAILED ${key}: ${String(err.message ?? err).split("\n")[0]}`);
      return false;
    });
    if (!ok) continue;
    uploaded[key] = hash;
    if (++done % 50 === 0) {
      writeFileSync(LOG, JSON.stringify(uploaded, null, 1));
      console.log(`  ${done} uploaded…`);
    }
  }
}
const PARALLEL = Number(process.env.PARALLEL ?? (s3 ? 48 : 8)); // uploads at a time
await Promise.all(Array.from({ length: PARALLEL }, worker));
writeFileSync(LOG, JSON.stringify(uploaded, null, 1));
console.log(`Done: ${done} uploaded.`);
if (failed.length) {
  console.log(`${failed.length} failed; run the script again to retry them.`);
  process.exitCode = 1;
}
