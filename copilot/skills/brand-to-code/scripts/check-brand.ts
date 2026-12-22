/**
 * Checks code against the colors of a DESIGN.md file. No dependencies, no network.
 *
 *   node check-brand.ts --design DESIGN.md --changed
 *   node check-brand.ts --design DESIGN.md src app/globals.css
 *
 * Exit codes: 0 nothing found, 1 findings, 2 wrong usage.
 */
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { extname, join, resolve } from "node:path";

type Rgb = [number, number, number];
type Line = { file: string; number: number; text: string };

const EXTENSIONS = new Set([".css", ".scss", ".less", ".html", ".vue", ".svelte", ".astro", ".js", ".jsx", ".ts", ".tsx"]);
const SKIPPED = new Set(["node_modules", "dist", "build", "out", "coverage", "vendor"]);
const MIN_CONTRAST = 4.5;
/** Largest difference per channel that is still the same color after a format conversion. */
const TOLERANCE = 2;
const PAIRS = [
  ["text", "bg"],
  ["button-text", "button-bg"],
];
const COLOR = /(?<![\w&/-])#(?:[0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{3,4})(?![\w-])|\b(?:rgb|hsl|oklch)a?\([^()]*\)/gi;

function fail(message: string): never {
  console.error(message);
  process.exit(2);
}

const clamp = (value: number) => Math.min(255, Math.max(0, Math.round(value)));

function hslToRgb(h: number, s: number, l: number): Rgb {
  const channel = (n: number) => {
    const k = (n + h / 30) % 12;
    return clamp(255 * (l - s * Math.min(l, 1 - l) * Math.max(-1, Math.min(k - 3, 9 - k, 1))));
  };
  return [channel(0), channel(8), channel(4)];
}

function oklchToRgb(lightness: number, chroma: number, hue: number): Rgb {
  const a = chroma * Math.cos((hue * Math.PI) / 180);
  const b = chroma * Math.sin((hue * Math.PI) / 180);
  const l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s = (lightness - 0.0894841775 * a - 1.291485548 * b) ** 3;
  const encode = (v: number) => clamp(255 * (v <= 0.0031308 ? 12.92 * v : 1.055 * v ** (1 / 2.4) - 0.055));
  return [
    encode(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
    encode(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
    encode(-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s),
  ];
}

/** Reads a color literal. Returns null for values that hold a variable or an expression. */
function parseColor(literal: string): Rgb | null {
  if (literal.startsWith("#")) {
    const digits = literal.slice(1);
    const full = digits.length <= 4 ? [...digits].map((digit) => digit + digit).join("") : digits;
    return [0, 2, 4].map((at) => Number.parseInt(full.slice(at, at + 2), 16)) as Rgb;
  }
  const [, name, body] = /^([a-z]+)\((.*)\)$/i.exec(literal) ?? [];
  const parts = (body ?? "").trim().split(/[\s,/]+/).slice(0, 3);
  if (parts.length < 3 || parts.some((part) => !/^-?[\d.]+(?:%|deg)?$/.test(part))) return null;
  const [x, y, z] = parts.map(Number.parseFloat) as Rgb;
  const kind = name.toLowerCase();
  if (kind.startsWith("rgb")) {
    return parts.map((part, at) => clamp(part.endsWith("%") ? [x, y, z][at] * 2.55 : [x, y, z][at])) as Rgb;
  }
  if (kind.startsWith("hsl")) return hslToRgb(((x % 360) + 360) % 360, y / 100, z / 100);
  return oklchToRgb(parts[0].endsWith("%") ? x / 100 : x, parts[1].endsWith("%") ? (y / 100) * 0.4 : y, z);
}

function luminance(color: Rgb): number {
  const [r, g, b] = color.map((value) => {
    const v = value / 255;
    return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrast(a: Rgb, b: Rgb): number {
  const [light, dark] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (light + 0.05) / (dark + 0.05);
}

const same = (a: Rgb, b: Rgb) => a.every((value, at) => Math.abs(value - b[at]) <= TOLERANCE);

function walk(path: string): string[] {
  if (!statSync(path).isDirectory()) return [path];
  return readdirSync(path)
    .filter((name) => !name.startsWith(".") && !SKIPPED.has(name))
    .flatMap((name) => walk(join(path, name)));
}

function readLines(file: string): Line[] {
  return readFileSync(file, "utf8")
    .split("\n")
    .map((text, at) => ({ file, number: at + 1, text }));
}

/** Lines added since the last commit, staged or not, and every line of new files. */
function changedLines(): Line[] {
  const git = (...args: string[]) => execFileSync("git", args, { encoding: "utf8", maxBuffer: 256 * 1024 * 1024 });
  const lines: Line[] = [];
  let file = "";
  let number = 0;
  let inHunk = false;
  const diff = git("-c", "core.quotePath=false", "diff", "HEAD", "--relative", "--no-color", "--no-ext-diff", "--unified=0", "--src-prefix=a/", "--dst-prefix=b/");
  for (const row of diff.split("\n")) {
    if (row.startsWith("diff --git ")) inHunk = false;
    else if (!inHunk && row.startsWith("+++ ")) file = row.slice(6).replace(/\t$/, "");
    else if (row.startsWith("@@")) {
      inHunk = true;
      number = Number(/\+(\d+)/.exec(row)?.[1]);
    } else if (inHunk && row.startsWith("+")) lines.push({ file, number: number++, text: row.slice(1) });
  }
  const added = git("ls-files", "--others", "--exclude-standard", "-z").split("\0").filter(Boolean);
  return [...lines, ...added.filter((path) => EXTENSIONS.has(extname(path))).flatMap(readLines)];
}

let design = "";
let changed = false;
const paths: string[] = [];
const args = process.argv.slice(2);
while (args.length > 0) {
  const arg = args.shift() as string;
  if (arg === "--design") design = args.shift() ?? "";
  else if (arg === "--changed") changed = true;
  else if (arg.startsWith("--")) fail(`Unknown option ${arg}`);
  else paths.push(arg);
}
if (!design || changed === paths.length > 0) fail("Usage: node check-brand.ts --design DESIGN.md (--changed | <path>...)");

let kit = "";
let lines: Line[] = [];
try {
  kit = readFileSync(design, "utf8");
  lines = changed ? changedLines() : paths.flatMap(walk).filter((path) => EXTENSIONS.has(extname(path))).flatMap(readLines);
} catch (error) {
  fail(error instanceof Error ? error.message : String(error));
}

const roles = new Map<string, string>();
for (const [, role, value] of kit.matchAll(/--brand-([a-z-]+):\s*(#[0-9a-f]{3,8})\b/gi)) roles.set(role, value);
if (roles.size === 0) fail(`${design} has no --brand-* colors`);
const brand = (kit.match(COLOR) ?? []).map(parseColor).filter((color) => color !== null);

const findings: string[] = [];
for (const [front, back] of PAIRS) {
  const [a, b] = [roles.get(front), roles.get(back)];
  const [x, y] = [a && parseColor(a), b && parseColor(b)];
  if (!x || !y) continue;
  const ratio = contrast(x, y);
  // Rounded down, so 4.499 is never shown as 4.50.
  if (ratio < MIN_CONTRAST) findings.push(`contrast   ${front} ${a} on ${back} ${b} is ${(Math.floor(ratio * 100) / 100).toFixed(2)}:1, needs ${MIN_CONTRAST}:1`);
}
const checked = lines.filter((line) => EXTENSIONS.has(extname(line.file)) && resolve(line.file) !== resolve(design));
for (const { file, number, text } of checked) {
  for (const literal of text.match(COLOR) ?? []) {
    const color = parseColor(literal);
    if (color && !brand.some((known) => same(known, color))) findings.push(`off-brand  ${file}:${number}  ${literal}`);
  }
}

for (const finding of findings) console.log(finding);
console.log(`${findings.length} findings in ${checked.length} lines, ${roles.size} brand roles`);
process.exit(findings.length > 0 ? 1 : 0);
