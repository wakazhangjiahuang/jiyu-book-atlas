#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..");
const cfg=JSON.parse(fs.readFileSync(path.join(root,"workbench.config.json"),"utf8"));
const src=JSON.parse(fs.readFileSync(path.join(root,cfg.registry_source),"utf8"));
if(!Array.isArray(src.assets))throw new Error("registry source needs assets[]");
const seen=new Set();
const assets=src.assets.map(a=>{
 if(!a.id||!a.title||!a.kind||!a.path)throw new Error("asset missing id/title/kind/path");
 if(seen.has(a.id))throw new Error("duplicate asset id: "+a.id);seen.add(a.id);
 const file=path.resolve(root,a.path);
 if(!file.startsWith(root+path.sep)||!fs.existsSync(file))throw new Error("asset path missing or unsafe: "+a.path);
 const b=fs.readFileSync(file);
 return {...a,bytes:b.length,sha256:crypto.createHash("sha256").update(b).digest("hex"),href:"../"+a.path.split("/").map(encodeURIComponent).join("/")};
});
const out={schema_version:"1.0",project:cfg.project,version:cfg.version,repository:cfg.repository,generated_at:new Date().toISOString(),asset_count:assets.length,assets};
fs.writeFileSync(path.join(root,cfg.registry_output),JSON.stringify(out,null,2)+"\n","utf8");
console.log("[OK] Asset registry built: "+assets.length+" assets.");
