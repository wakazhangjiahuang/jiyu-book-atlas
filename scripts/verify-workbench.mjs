#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..");
const req=[
  "index.html",".nojekyll","README.md","PAGES_SETUP.md","workbench.config.json",
  "workbench/index.html","workbench/README.md","workbench/registry.source.json",
  "workbench/registry.json","workbench/handoff.schema.json",
  "examples/《原则》样例.html","examples/principles-golden-sample.html",
  "examples/principles_data.json","templates/jiyu_book_atlas_v5.html",
  "schemas/atlas_data.schema.json","scripts/compile_atlas.py","scripts/verify_atlas.py"
];
const missing=req.filter(p=>!fs.existsSync(path.join(root,p)));
if(missing.length)throw new Error("missing required files: "+missing.join(", "));
const cfg=JSON.parse(fs.readFileSync(path.join(root,"workbench.config.json"),"utf8"));
const src=JSON.parse(fs.readFileSync(path.join(root,cfg.registry_source),"utf8"));
const reg=JSON.parse(fs.readFileSync(path.join(root,cfg.registry_output),"utf8"));
const hs=JSON.parse(fs.readFileSync(path.join(root,"workbench/handoff.schema.json"),"utf8"));
if(reg.version!==cfg.version)throw new Error("registry version does not match workbench.config.json");
if(!Array.isArray(reg.assets)||reg.assets.length!==src.assets.length)throw new Error("registry/source asset count mismatch");
if(hs.properties?.artifact_type?.const!=="jiyu-book-atlas-handoff")throw new Error("handoff schema mismatch");
const ids=new Set();
for(const a of reg.assets){
  if(ids.has(a.id))throw new Error("duplicate asset id: "+a.id);
  ids.add(a.id);
  const file=path.resolve(root,a.path);
  if(!file.startsWith(root+path.sep)||!fs.existsSync(file))throw new Error("broken registry path: "+a.path);
  if(!a.preview_mode||!a.preview_status||!a.implementation_status||!Array.isArray(a.operations)||!a.operations.includes("copy"))throw new Error("asset capability metadata incomplete: "+a.id);
}
const original=fs.readFileSync(path.join(root,"examples/《原则》样例.html"));
const alias=fs.readFileSync(path.join(root,"examples/principles-golden-sample.html"));
if(!original.subarray(0).equals(alias))throw new Error("ASCII golden HTML alias differs from original file");
if(!original.toString("utf8").trimStart().toLowerCase().startsWith("<!doctype html"))throw new Error("golden sample is not a complete HTML document");
if(!original.toString("utf8").includes("</html>"))throw new Error("golden sample closing HTML tag missing");
if(!reg.assets.some(a=>a.id==="principles-html"&&a.kind==="html"&&a.path==="examples/principles-golden-sample.html"))throw new Error("golden sample is not registered on the ASCII-safe route");
const app=fs.readFileSync(path.join(root,"workbench/index.html"),"utf8");
const vm=await import("node:vm");
const inlineScripts=[...app.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
if(!inlineScripts.length)throw new Error("workbench inline script missing");
for(let i=0;i<inlineScripts.length;i++)new vm.Script(inlineScripts[i],{filename:"workbench-inline-"+i+".js"});
for(const marker of [
  "registry.json","atlas-handoff.json","jiyu-book-atlas-handoff","jiyu-book-atlas-result",
  "verify_atlas.py","localStorage",'id="view-golden"','id="goldenFrame"','id="openGolden"',
  "allowfullscreen","categoryFilter","header-links","copyBtn","principles-golden-sample.html",
  "打开资产网页","查看源码"
])if(!app.includes(marker))throw new Error("workbench marker missing: "+marker);
if(/<script[^>]+src=["']https?:\/\//i.test(app)||/<link[^>]+href=["']https?:\/\//i.test(app))throw new Error("external CDN reference found");
const landing=fs.readFileSync(path.join(root,"index.html"),"utf8");
if(!landing.includes('href="workbench/"')||!landing.includes("principles-golden-sample.html"))throw new Error("root landing page links are incomplete");
const readme=fs.readFileSync(path.join(root,"README.md"),"utf8");
if(!readme.includes("https://wakazhangjiahuang.github.io/jiyu-book-atlas/")||!readme.includes("PAGES_SETUP.md"))throw new Error("README public entry or setup instructions missing");
console.log("[OK] Workbench verified: "+reg.assets.length+" assets, inline JS syntax, stable IDs, capability metadata, ASCII golden alias, direct navigation, and handoff contract.");
