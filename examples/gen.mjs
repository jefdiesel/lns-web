const { formatLinksList, parseLinksList, sha256HexBytes, resolveLinksSync } = await import(process.env.LNS_LOGIC_MJS || '../lns-browser/basecamp/qml/logic.mjs');
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
const h = (b) => createHash("sha256").update(b).digest("hex");
const idx = readFileSync("site/index.html"), css = readFileSync("site/style.css"), intro = readFileSync("site/docs/intro.html");
const docs = formatLinksList({ index: null, entries: [{ name: "intro.html", kind: "file", cid: "CIDintrohtml", sha256: h(intro) }] });
const docsSha = h(Buffer.from(docs.text));
const root = formatLinksList({ title: "Alice", index: "index.html", entries: [
  { name: "style.css", kind: "file", cid: "CIDstylecss", sha256: h(css) },
  { name: "index.html", kind: "file", cid: "CIDindexhtml", sha256: h(idx) },
  { name: "docs", kind: "dir", cid: "CIDdocslist", sha256: docsSha } ] });
console.log("DOCS:\n" + docs.text); console.log("docs sha", docsSha, Buffer.byteLength(docs.text));
console.log("ROOT:\n" + root.text); console.log("root sha", h(Buffer.from(root.text)), Buffer.byteLength(root.text));
console.log("sizes", idx.length, css.length, intro.length);
const pr = parseLinksList(root.text), pd = parseLinksList(docs.text);
const r = resolveLinksSync(pr, "/docs/intro.html", (cid, sha) => ({ ok: true, list: pd, sha256: docsSha }), new Map());
console.log(JSON.stringify({ ok: r.ok, status: r.status, resolved: r.resolvedPath, cid: r.entry && r.entry.cid, fv: r.foldersVerified }));
