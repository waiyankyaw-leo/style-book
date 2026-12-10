// Usage: node lint.mjs <path-to-node_modules-parent> <DESIGN.md>
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { join } from "node:path";

const [, , pkgRoot, file] = process.argv;
const mod = await import(
  pathToFileURL(join(pkgRoot, "node_modules/@google/design.md/dist/linter/index.js")).href
);
const report = mod.lint(readFileSync(file, "utf8"));
const r = await report;
const out = { summary: r.summary, findings: (r.findings || []).filter(f => f.severity !== "info") };
const info = (r.findings || []).filter(f => f.severity === "info");
out.infoCount = info.length;
out.infoSample = info.slice(0, 8);
console.log(JSON.stringify(out, null, 2));
