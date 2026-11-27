const { publishSite } = await import(process.env.LNS_PUBLISH_MJS || '../lns-gateway/publish.mjs');
const r = await publishSite("site", "alice", { dryRun: true, noDiff: true, title: "Alice" });
console.log(r.rootText); console.log(r.rootSha256, r.namesCommand);
