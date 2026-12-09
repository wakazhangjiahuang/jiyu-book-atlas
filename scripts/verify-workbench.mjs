#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..");
const req=["index.html",".nojekyll","workbench.config.json","workbench/index.html","workbench/README.md","workbench/registry.source.json","workbench/registry.json","workbench/handoff.schema.json","examples/《原则》样例.html","examples/principles_data.json","templates/jiyu_book_atlas_v5.html","schemas/atlas_data.schema.json","scripts/compile_atlas.py","scripts/verify_atlas.py"];
const missing=req.filter(p=>!fs.existsSync(path.join(root,p)));
if(missing.length)throw new Error("missing required files: "+missing.join(", "));
const cfg=JSON.parse(fs.readFileSync(path.join(root,"workbench.config.json"),"utf8"));
const reg=JSON.parse(fs.readFileSync(path.join(root,cfg.registry_output),"utf8"));
const hs=JSON.parse(fs.readFileSync(path.join(root,"workbench/handoff.schema.json"),"utf8"));
if(!Array.isArray(reg.assets)||reg.assets.length<8)throw new Error("registry asset count too small");
if(hs.properties?.artifact_type?.const!=="jiyu-book-atlas-handoff")throw new Error("handoff schema mismatch");
const ids=new Set();
for(const a of reg.assets){if(ids.has(a.id))throw new Error("duplicate asset id: "+a.id);ids.add(a.id);const f=path.resolve(root,a.path);if(!f.startsWith(root+path.sep)||!fs.existsSync(f))throw new Error("broken registry path: "+a.path);}
const app=fs.readFileSync(path.join(root,"workbench/index.html"),"utf8");
for(const marker of ["registry.json","atlas-handoff.json","jiyu-book-atlas-handoff","jiyu-book-atlas-result","verify_atlas.py","localStorage","id=\"view-golden\"","id=\"goldenFrame\"","id=\"openGolden\"","allowfullscreen","examples/《原则》样例.html"])if(!app.includes(marker))throw new Error("workbench marker missing: "+marker);
const golden=fs.readFileSync(path.join(root,"examples/《原则》样例.html"),"utf8");
if(!/^<!doctype html/i.test(golden.trim())||!golden.includes("</html>")||!golden.includes("<script"))throw new Error("golden sample is not a complete runnable HTML document");
if(!reg.assets.some(a=>a.id==="principles-html"&&a.kind==="html"&&a.path==="examples/《原则》样例.html"))throw new Error("golden sample is not registered as an HTML preview asset");
if(/<script[^>]+src=["']https?:\/\//i.test(app)||/<link[^>]+href=["']https?:\/\//i.test(app))throw new Error("external CDN reference found");
if(!fs.readFileSync(path.join(root,"index.html"),"utf8").includes("workbench/"))throw new Error("root index does not route to workbench");
console.log("[OK] Workbench verified: "+reg.assets.length+" registered assets, bidirectional handoff, embedded runnable golden HTML and offline dependencies.");
