# LNS web: sources for every number, limit and rule

Fact-check list for the pages in `site/`. Each line names the source read on 2026-11-27.
Where sources disagreed, the code wins and the disagreement is listed under "Contradictions".

Path keys:

- **B** = `~/logos/lns-browser-fix3/lns-browser` at `4a3c32a` (Names Browser 0.4.6 / core 0.3.6). `B/rs/` = `basecamp-module/rust-lib/src/`, `B/qml/` = `basecamp/qml/`.
- **G** = `/private/tmp/claude-501/-Users-jef-logos/5084a9c3-8788-4b77-a3dc-7427e0f50e65/scratchpad/gwdeploy3/lns-gateway/` (live gateway round 3 and `lns publish`; temporary folder, no repo).
- **S** = `~/logos/worktrees/public-wait-5` at `766595d` (Logos Names `SPEC.md`, `core/`, `seal/`, `cli/`). The `lez-0.4` branch of `~/logos/logos-names` has the same `seal` limits.
- **R** = `~/logos/lns-security-report/LNS-WEB-SECURITY-REPORT.md` (2026-11-27).
- **M** = `~/.claude/projects/-Users-jef-logos/memory/` notes (`lns-sites-design.md`, `lns-gateway-subdomains.md`, `lns-browser-capabilities-plan.md`).
- **W** = `~/logos/lns-web-site` (this repo; `lns.json`, the previous `site/index.html` at `8455e71`).

## index.html (Overview, §1)

| Fact | Source |
|---|---|
| Builds: Names Browser 0.4.6 / core 0.3.6; gateway round 3 live; sanitizer revision `s4` (was `s3` until 2026-11-28) | R §1, §2; G `sanitize.mjs` `SANITIZER_REVISION = "s3"` |
| Registry `6Yxj5k8AiuBSuMAYVQFGrYKjJGUSSaWWgoB9D9XXN3gA`, LEZ 0.4 rc3 | W `lns.json`; B `README.md`; G `README.md` (`registry` default) |
| Default RPC `https://lez.nameswallet.app/` | G `README.md` `rpc` field; G `GATEWAY.md` `LNS_SEQUENCER_URL` |
| "no web engine for pages: no WebKit, no Chromium, no JavaScript engine for pages" | R §9 claim 1 (true wording) |
| Life of a request steps | B `qml/Main.qml:1753` `loadNativeStaticNavigation`, `:1876` `fetchCidPageNative`; B `rs/links.rs:502` `resolve_links_tree`; S `SPEC.md` §3, §4, §6 |
| Example hashes (`46e9b706…`, `46340f14…`, `8986a160…`) | computed by `scratchpad/webguide/example/gen.mjs` with B `formatLinksList`; checked with `publishSite` dry run (same file hashes) |
| One record update, fee independent of size | M `lns-sites-design.md` ("profile update ≈250k"); G `README.md` step 5 ("~250,000 LEZ") |
| Capabilities "planned, not built" | M `lns-browser-capabilities-plan.md` |
| Record not checked by hash (RPC) | R §4d X1, §7 |

## names/ (§4)

| Fact | Source |
|---|---|
| Name: 1–32 of `a-z 0-9 -`, no leading/trailing `-`; bare; normalisation (trim, lower, `lns:`, `@`, `.lez`) and MUST | S `SPEC.md:64-85` (§2); B `rs/links.rs:101` `is_valid_lns_name`, `:252` `parse_url`; B `qml/logic.mjs:429` `normalizeName` |
| No subnames (no dots) | M `lns-sites-design.md`; G `reserved.mjs` `parseGatewayHost` (`multi_level`) |
| Argon2id params, `id`, `key` | S `SPEC.md:87-114` (§3); G `derive.mjs:18-31` |
| Record/page PDA seeds | S `SPEC.md:116-140` (§4); S `core/src/lib.rs:77-78` |
| 70–140 ms, 64 MiB, SHOULD derive once | S `SPEC.md` §3 |
| Gateway at most 2 derivations at once | G `GATEWAY.md` `GATEWAY_ARGON2_CONCURRENCY` default 2 |
| Sealed record ≤ 12,288 bytes | S `SPEC.md:168`; S `core/src/lib.rs:72` `MAX_SEALED_RECORD_LEN` |
| ≤ 16 texts, key 1–32 `[a-z0-9-_.]`, value ≤ 512 bytes | S `SPEC.md:205-216`; S `seal/src/lib.rs:35-37`, `:125` `validate_profile` |
| Padding to 256 | S `SPEC.md` §5; S `seal/src/lib.rs` `PROFILE_PADDING` |
| Profile name mismatch → nothing set; 30-day grace | S `SPEC.md` §5, `:243`; G `derive.mjs` `readRecord`, `resolveNameWithDerived` |
| Bind record to requested name | B `qml/logic.mjs:625` `extractSiteInfo` (Round 3 Finding 1) |
| `cid` 8–128 alnum; prefix `cid=`/`cid:`/`cid://` stripped | B `qml/logic.mjs:625-640`; B `rs/storage.rs:46` `is_valid_cid` |
| `display` 200 / `bio` 500, BiDi stripped | B `qml/logic.mjs:625-660` (`sanitizeDisplayText(…, 200/500)`), `:5265` |
| `cid.type` values `links`/`manifest`/`single` | G `publish.mjs:357` (`cid.type=links`); B `qml/logic.mjs:3079` `normalizeVerifiedSiteRecord`; B `DESIGN.md` (old values) |
| `gateway=off`, `gateway.index=on` | G `serve.mjs` (texts.gateway, texts["gateway.index"]); G `GATEWAY.md` §2 |
| Refuse `cid` without `cid.sha256` | B `qml/Main.qml:1792`; G `serve.mjs:1071` (502 "Unverified site root") |
| `cid` takes precedence over page | B `qml/Main.qml:1801` ("Fallback: on-chain SetPage"); G `serve.mjs:1171` |
| Page: content type 1–64, sealed ≤ 81,920, AD `logos-names/v5/page` | S `SPEC.md:170`, `:218-224`; S `core/src/lib.rs:75`; S `seal/src/lib.rs:40` |
| Keep HTML ≤ 78 KB | B `AGENT.md` §1; B `README.md` |
| On-chain HTML only at `/` and `/index.html` | B `qml/Main.qml` (single-page on-chain branch after `:1830`) |
| On-chain links list < 10,240 bytes, content type `; version=1` | B `qml/Main.qml:1806-1810`; G `serve.mjs:1241`; G `publish.mjs:366` `buildNamesSetPageCommand`, `:544` |
| Gateway hashes on-chain page for banner/blocklist | G `serve.mjs` `loadSiteRoot` (`sha256Hex(page.body)`) |
| Page costs 5 KB 1.1M / 23 KB 4.2M / 46 KB 8.7M / 78 KB 14.5M, measured 2026-11-25; profile update ≈250k | M `lns-sites-design.md` |
| "185 to 220 LEZ per byte" | derived: 14.5M/78,000 ≈ 186; 1.1M/5,000 = 220 |
| Avatar `data:` URL ≤ 12 KiB, ≤ 256×256, no fetch | B `qml/logic.mjs:42`, `:617`; B `rs/cache.rs:33-34`, `:615`; S `SPEC.md:290` |
| Icon rules in `lns publish` (PNG/JPEG/GIF/WebP, 12 KiB, 256×256, no `.ico`/`.svg`) | G `README.md` "Site icon" |
| Avatar vs 512-byte text limit (open question) | S `seal/src/lib.rs:37`, `:134`; S `cli/src/main.rs:1902` (`validate_profile` before sealing), `:4323` (`--avatar` → `image_data_url`, no size cap) |
| URL ≤ 2,048 bytes, BiDi/control refused | B `rs/links.rs:23`, `:252-262`; B `qml/logic.mjs:560` |
| Shareable `name/path`, `lns:`, `@` | B `rs/links.rs:252` `parse_url`; M `lns-sites-design.md` |
| `cid://` not rendered; not fetched as a subresource | B `qml/Main.qml:1763-1769`; B `rs/lib.rs:1282` `resolve_asset_target`; G `sanitize.mjs` `rewriteHref`/`rewriteLocalAssetUrl` (`resolveCidUrl`) |
| SetRecord whole profile; confirm by reading back | S `SPEC.md` §8 (`:455`) |
| Browser resolves on every load/click | R §4d X3 (`Main.qml:1489`) |
| Gateway record cache 60 s; HTML `s-maxage=120` | G `gateway-config.mjs:220`; G `serve.mjs:73` `CACHE_CONTROL_SHORT` |
| Transfer/release empty profile and page | S `SPEC.md` §8 rules |

## format/ (§5)

| Fact | Source |
|---|---|
| Header `# lns-links/1`, media type `text/vnd.logos.lns-links` | B `rs/links.rs:17-18`; B `qml/logic.mjs:14-15` |
| ≤ 2 MiB, ≤ 10,000 entries, depth 32 | B `rs/links.rs:19-22`; B `qml/logic.mjs:16-19` |
| Control chars other than TAB/CR/LF rejected | B `rs/links.rs:336` `parse_links_list`; B `qml/logic.mjs:1342` |
| Lines split on LF, CR stripped, trimmed, blank ignored | same functions |
| `# index` (default `index.html`, one only, valid name), `# title` (200 chars, cleaned), other `#` = comment | B `rs/links.rs` `parse_links_list` (index/title branch); B `rs/links.rs:134` `clean_display_text` |
| Entry 2 or 3 fields; name rules; CID 8–128 alnum; SHA 64 hex lowered; duplicates reject | B `rs/links.rs:163` `is_valid_segment_name`, `:113` `is_valid_sha256`, `parse_links_list`; B `qml/logic.mjs:901` `isValidSegmentName` |
| BiDi set (U+061C, 200B–200F, 2028, 2029, 202A–202E, 2066–2069, FEFF) | B `rs/links.rs:117` `is_bidi_or_control` |
| Entries without hash not fetched | B `qml/Main.qml:2759`, `:2776`; G `serve.mjs:1787` (`requireSha256: true`); G `links.mjs` `resolveLinksTree` |
| Publisher always writes hash | G `publish.mjs:453` `publishDir` |
| Canonical form (title, index, sorted by UTF-8 bytes, LF) | B `qml/logic.mjs:1446` `formatLinksList`, `:1324` `cmpCodePoint`; B `rs/links.rs:445` `format_links_list`; G `publish.mjs` `publishDir` (title root only; index only if `index.html` exists) |
| Parsers sort, don't require order | B `qml/logic.mjs` `parseLinksList` (`entries.sort`); B `rs/links.rs` (`BTreeMap`) |
| Lists uploaded as `text/plain`, `lns-links.txt` | G `publish.mjs` `publishDir` (`client.upload(listBytes, { filename: "lns-links.txt", contentType: "text/plain" })`) |
| Path normalisation | B `rs/links.rs:208` `normalize_links_path`; B `qml/logic.mjs:505` `normalizePath` |
| Walk algorithm, `/docs` = `/docs/` | B `rs/links.rs:502` `resolve_links_tree`; B `qml/logic.mjs:1510` `stepLinksResolve` |
| Gateway: canonical percent-encoding only | G `serve.mjs` `isCanonicalRequestPath` |
| Pinning root: `cid`, `cid.sha256`, `cid.type=links` | G `publish.mjs:357` `buildNamesProfileCommand` |
| On-chain root needs Basecamp Storage module | B `qml/Main.qml:1806-1830` |
| Legacy single file (HTML/plain only at gateway) and JSON manifest fields | G `serve.mjs` `loadSiteRoot` (415 "Single-file CID root must be HTML or plain text"); B `DESIGN.md` §2 manifest schema; B `qml/logic.mjs:889` `tryParseManifestJson` |
| Gateway ignores manifest `contentType` | G `serve.mjs` (Route 4 comment) |
| Publisher defaults 2,000 files / 200 MiB / 100 MiB | G `single-publish.mjs:50-52`; G `README.md` `maxFiles` row |
| Diff reads ≤ 50,000 files and folders | G `publish.mjs:339` |
| Parsers "kept in step and tested" | W old `site/index.html` (round 4 summary: "made to agree byte for byte"); B `rs/links.rs:1-9` ("Mirrors logic.mjs verbatim") |

## appendix/

| Fact | Source |
|---|---|
| Grammar | B `rs/links.rs` `parse_links_list`, `is_valid_segment_name`, `is_bidi_or_control`; B `storage.rs:46`; B `qml/logic.mjs` `parseLinksList` |
| B.1 limits | S `core/src/lib.rs:64`, `:72`, `:75`, `:126`; S `seal/src/lib.rs:35-40`; B `rs/links.rs:23` |
| B.2 limits | B `rs/links.rs:17-24`, `:163`; B `rs/storage.rs:46` |
| Browser cache 200 MiB, 16 MiB per file, oldest first | B `rs/cache.rs:1-13`, `:27-28` |
| Folder-list cache 64 | B `rs/links.rs:24` `MAX_FOLDER_CACHE_ENTRIES` |
| Last verified versions 256 | B `qml/logic.mjs:3111` |
| Downloads per page 16 | B `rs/static_render.rs:47`, `rs/sanitize.rs:33`; B `qml/logic.mjs:35` |
| Gateway 10 MiB inline / 25 MiB download; on-chain body 80 KiB; list 2 MiB | G `GATEWAY.md` §2; G `serve.mjs:64-65` |
| Gateway folder cache bounded | W old page (round 2 "Caches capped by size"); G `serve.mjs:621` `folderCache = new ByteBoundedLruCache` |
| B.4 rendering caps (512 KiB, 256 KiB, 6,000, 64, 4,096, 16, 16, 8, 200) | B `rs/static_render.rs:28-50`; B `STATIC-PROFILE.md` §1 |
| SVG 64 KiB, 256 ops each, 1,024 per page | B `rs/sanitize.rs:26-31`; B `qml/logic.mjs:22`, `:29` |
| Image 4 MiB, 4,096 px, 16 MP, 64 MP/page; font 4 MiB | B `rs/cache.rs:30-32`; B `rs/lib.rs:935`, `:1130`; B `STATIC-PROFILE.md` §1 |
| Example files, lists, sizes, hashes | `scratchpad/webguide/example/` (`gen.mjs`, `pub.mjs` output) |
| This site's `lns.json` | W `lns.json` (title changed to "LNS web" in this commit) |
| References | RFC numbers/titles/dates: standard citations; Logos Names spec version: S `SPEC.md:1-6`; source names/commit: R §2 |

## LNS web: sources for §6 Verification and §7 Content profile

Fact-check list for `site/verification/index.html` and `site/profile/index.html`. Read on 2026-11-27.
Where sources disagreed, the code wins and the disagreement is listed under "Contradictions".

Path keys (same as `SOURCES.md`):

- **B** = `~/logos/lns-browser-fix3/lns-browser` at `4a3c32a` (clean tree). `B/rs/` = `basecamp-module/rust-lib/src/`, `B/qml/` = `basecamp/qml/`.
- **G** = `/private/tmp/claude-501/-Users-jef-logos/5084a9c3-8788-4b77-a3dc-7427e0f50e65/scratchpad/gwdeploy3/lns-gateway/` (round-3 gateway).
- **R** = `~/logos/lns-security-report/LNS-WEB-SECURITY-REPORT.md`.

### verification/ (§6)

| Fact | Source |
|---|---|
| Hash compared after fetch, Storage module path (QML) | B `qml/Main.qml:3071` `finishBasecampDownloadBytes`, compare at `:3091` |
| Hash compared after fetch, HTTP path (Rust) | B `rs/storage.rs:242` `download`, compare `:281-289` |
| Gateway hash check before any byte is sent | G `serve.mjs:865` `downloadVerified`, `:895-896`; G `storage.mjs:352-360`; G `serve.mjs:10` (header comment) |
| CID form 8–128 ASCII alphanumerics | B `qml/logic.mjs:6` `CID_RE`; B `rs/storage.rs:46-48` `is_valid_cid` |
| SHA-256 64 hex, compared lower case | B `qml/logic.mjs:7` `SHA256_RE`; B `rs/cache.rs:1157` |
| CID multihash never checked against bytes | grep for `multihash`/`multibase` in B `rs/`, B `qml/` and G: no hits |
| `cid=`/`cid:`/`cid://` prefix stripped; invalid CID = no site | B `qml/logic.mjs:627-631` `extractSiteInfo` |
| Record bound to the typed name, not RPC `record.name` | B `qml/logic.mjs:642-648`; B `qml/Main.qml:1780-1782` |
| `cid` without valid `cid.sha256` refused (browser) | B `qml/Main.qml:1786-1794` |
| Same, gateway 502 "Unverified site root" | G `serve.mjs:1066-1072` `loadSiteRoot` |
| Bare `cid://` address refused | B `qml/Main.qml:1762-1771` |
| Folder list hashed before parse; unpinned entry refused | B `qml/logic.mjs:1596` `resolveLinksSync`, `:1638-1673`; B `rs/lib.rs:1286-1317`; B `qml/Main.qml:2759`, `:2776` |
| Gateway `requireSha256: true` | G `serve.mjs:1787` |
| Fetch caps, Storage module path: list 2 MiB, page 512 KiB, CSS 256 KiB, SVG 64 KiB, other 4 MiB | B `qml/Main.qml:2825-2835` |
| SVG sniffed in first chunk, cap 64 KiB | B `qml/Main.qml:452-459` |
| Fetch cap, HTTP path: 10 MiB | B `rs/storage.rs:21` `MAX_DOWNLOAD_BYTES` |
| HTTP path: raster image over 4 MiB / SVG over 64 KiB not drawn | B `rs/lib.rs:1346-1347`, `:1397`, `:1503-1505` |
| `cid://` subresource never fetched by browser; unpinned path skipped and counted | B `rs/lib.rs:1273` `resolve_asset_target`, `:1282-1285`, `:1318-1325`; `skipped_unverified` at `:1376`, `:1495-1499` |
| Gateway resolves only listed `cid://` references | G `serve.mjs:1342` |
| Image magic bytes PNG/JPEG/GIF/WebP checked after hash | B `rs/cache.rs:1166-1172` `put_verified`, `:471` `sniff_image_extension` |
| Font magic bytes; private family name from hash | B `rs/cache.rs:340` `sanitize_and_isolate_font`, `:95` `private_font_family_for_sha` |
| Disk cache `<sha256>.<ext>`, 200 MiB total, 16 MiB per file, oldest evicted | B `rs/cache.rs:1-13` (module doc), `:27-28`, `:1589` `enforce_size_cap` |
| Every read re-hashes, delete on mismatch; symlinks refused | B `rs/cache.rs:1255` `get_verified`, `:1286-1291`, `:1361-1374` |
| Memory caches: core 64 entries / 16 MiB; folder cache 64; QML caches 128 | B `rs/cache.rs:37-38`; B `rs/links.rs:24` `MAX_FOLDER_CACHE_ENTRIES`; B `qml/logic.mjs:41` |
| Caches keyed by SHA-256, never by CID | B `qml/logic.mjs:998-1039`; B `rs/cache.rs:1141-1144` (doc), `:1253-1254` |
| Gateway blob cache keyed by SHA-256 | G `serve.mjs:626`, `:897` `blobCache.set(expSha, blob)` |
| Gateway blocklist checked before fetch, 451 | G `serve.mjs:908-914` |
| Last verified site recorded per name, up to 256 names; not for on-chain pages | B `qml/Main.qml:1184-1197`; B `qml/logic.mjs:3108-3113` |
| Stale shown when record pins a different root | B `qml/logic.mjs:3115-3120` `hasDifferentVerifiedRoot`; B `qml/Main.qml:1866-1931` |
| Storage module path skips stale when new root already in disk cache | B `qml/Main.qml:1913-1925` |
| Older version uses cached verified files only, no network | B `qml/Main.qml:2078-2080` (Round 3 Finding 2 comment) |
| Badge "older version", `verified: false`; banner texts | B `qml/logic.mjs:3213-3218` `formatBadgeState`, `:3134-3148` `formatStaleVersionBanner`, `:3150` `staleVersionTabState` |
| New version replaces stale under fresh navSeq; failure keeps stale | B `qml/Main.qml:1940-1945`, `:1986-1990`; B `qml/logic.mjs:3174-3209` |
| Clear history drops stored versions | B `qml/logic.mjs:5350-5352` |
| Claim 6 wording | R §9 row 6 |
| Gateway: 24 h stale-if-error name cache; 60 s TTL; CDN `stale-if-error=86400` | G `serve.mjs:1053-1056`; G `gateway-config.mjs:218-226`; G `serve.mjs:73` |
| Download extensions (lgx, zip, dmg, pdf, …) | B `rs/links.rs:651-676` `is_binary_download_path` |
| Download confirmation with filename, CID, hash; unpinned refused | B `qml/logic.mjs:1274-1303` `prepareDownloadConfirmation`; B `qml/Main.qml:1011-1018`, `:1020` |
| Filename rules (BiDi/control, leading dot, `/ \ : * ? " < > \|`) | B `qml/logic.mjs:911-930` `validateSaveFilename` |
| Staged in cache, re-hashed, moved to Downloads only on match | B `rs/lib.rs:3436-3480` (direct path), `:3563-3600` `finalize_staged_download_in_dir`; B `qml/Main.qml:497-512` |
| At most 16 download buttons | B `qml/logic.mjs:35`; B `rs/static_render.rs:47` |
| On-chain page: HTML only at `/` or `/index.html`; "✓ ON CHAIN" | B `qml/Main.qml:1838-1855`; B `qml/logic.mjs:3230-3231` |
| On-chain root list hashed locally (cache key only) | B `qml/Main.qml:1830` `sha256HexUtf8(pg.text)` |
| On-chain list < 10,240 bytes | B `qml/Main.qml:1808`; B `qml/logic.mjs:16`; G `serve.mjs:1240` |
| Gateway on-chain page ≤ 80 KiB | G `serve.mjs:64`, `:1213` |
| Avatar: ≤ 12 KiB, png/jpeg/gif/webp, base64 checked, magic matches, ≤ 256×256; letter tile on failure | B `rs/cache.rs:33-34`, `:615-700`; B `qml/logic.mjs:617-623`; B `qml/Main.qml:1274-1293` |
| Avatar hash computed from its own bytes | B `rs/cache.rs:1244-1247` |
| RPC answer not verified; claim 4 wording | R §1, §7, §9 row 4 |
| Storage and seed peer can withhold, not change | R §7 |

### profile/ (§7)

| Fact | Source |
|---|---|
| Profile name, Qt Quick, no web engine, ignored = never run or fetched | B `STATIC-PROFILE.md` intro; R §9 claim 1 |
| Allowed elements (49 + `details`, `summary`, `svg`) | B `rs/static_render.rs:54-61` |
| Removed with content (20 tags incl. `button`) | B `rs/static_render.rs:65-69`, `:1336` |
| Unknown tags ignored, content kept | B `rs/static_render.rs:1461-1464` |
| Attributes, `meta charset` only, `link rel=stylesheet` | B `STATIC-PROFILE.md` §2 |
| Title 200 chars | B `rs/static_render.rs:50` |
| Hidden content dropped; `position` etc. read only for this | B `rs/static_render.rs:4394-4433` `is_visually_hidden_or_offscreen`, `:3030-3100`; no positioning code in B `qml/StaticNode.qml` |
| Links: `lns://`, `cid://`, relative, safe `https://`; other schemes and `#…` removed; 1,024-byte href | B `rs/sanitize.rs:25`, `:563-585` `resolve_safe_link`; B `rs/static_render.rs:4755`, `:4828` |
| `cid://` link refused on open | B `qml/Main.qml:1762-1771` |
| URL 2,048 bytes | B `rs/links.rs:23`, `:257` |
| `data:` image ≤ 256 KiB in `img` | B `rs/static_render.rs:51`, `:4452-4460` |
| Raster 4 MiB; 4,096 px; 16 MP; 64 MP per page | B `rs/lib.rs:1346`; B `rs/cache.rs:30-32` |
| N1 page budget partly fixed (~2×) | R §5 |
| SVG subset: `svg defs g path use rect circle polygon`, stroke attributes, translate | B `rs/sanitize.rs:1565-1800` (tag handling), `:38-56` (`SvgOp` fields) |
| SVG rejection strings | B `rs/sanitize.rs:1104-1122`; xmlns allowance `:1042` |
| SVG caps: 64 KiB, 256 ops, 64 `use`, 64 KiB path, 2,048 px canvas, 100:1 viewBox | B `rs/sanitize.rs:26-30`, `:35`, `:1541`, `:1669` |
| Page SVG caps: 1,024 ops, 128 KiB path | B `rs/static_render.rs:48-49`, `:4506` |
| Selectors, specificity, cascade, inheritance, `var()` depth 8 | B `STATIC-PROFILE.md` §3; B `rs/static_render.rs:9-12` (doc), `:39`, `:2748` |
| Selector caps 64 per rule, 16 parts (over = never matches) | B `rs/static_render.rs:34-35`, `:1725`, `:2159-2163` |
| `@media` features | B `rs/static_render.rs:1691`, `:2101-2107` |
| `@font-face`; data font ≤ 512 KiB; 16 fonts; 4 MiB per font | B `rs/static_render.rs:38`, `:52`, `:1706-1707`, `:1915`; B `rs/lib.rs:1130-1131` |
| `@import` and other statement at-rules ignored | B `rs/static_render.rs:1674` |
| Declaration dropped if value has `expression(`, `javascript:`, `http://`, `https://`, `@import`, or `url(` outside `@font-face` | B `rs/static_render.rs:1826-1836` |
| Property list | B `STATIC-PROFILE.md` §3 table; cross-checked with the `match` arms in B `rs/static_render.rs:2950-3640` |
| `list-style`, `list-style-type` values | B `rs/static_render.rs:3012-3029` |
| HTML 512 KiB, 6,000 nodes, depth 64, CSS 256 KiB, 4,096 rules, 16,384 decls, 16 sheets | B `rs/static_render.rs:28-37`, `:829-862`, `:849-851`, `:1258`, `:1382` |
| Gateway CSP (meta and HTTP) | G `sanitize.mjs:7-35` |
| Gateway drops (`script`, `iframe`, … `fencedframe`; `embed`, `base`, …) | G `sanitize.mjs:59-73` |
| Gateway `meta` name allowlist, no `http-equiv` | G `sanitize.mjs:76-87` |
| Gateway SVG allowlist and drop list | G `sanitize.mjs:876-918` |
| Gateway `@import` kept only for local path | G `sanitize.mjs:611-632` |
| Gateway CSS is a denylist, not the profile | G `sanitize.mjs:331-333`, `:603-609` |
| Gateway external links get `noopener noreferrer` | G `sanitize.mjs:1199-1201` |
| Gateway banner page cannot hide | R §7 ("A 'user site' banner the page cannot hide") |
| This site's stylesheet: two declarations outside the profile | W `site/style.css:1-5` |

### Contradictions (code wins)

1. **`button`**: `STATIC-PROFILE.md` §2 says ignored safely; B `rs/static_render.rs:65-69` removes it with content.
2. **SVG ops**: `STATIC-PROFILE.md` §1 says "max 512 draw ops"; B `rs/sanitize.rs:27` `MAX_SVG_OPS = 256`.
3. **`cid://`**: `STATIC-PROFILE.md` §1 says `cid://` links navigate and `cid://` subresources load. B `qml/Main.qml:1762-1771` refuses `cid://` navigation; B `rs/lib.rs:1282-1285` never fetches a `cid://` subresource.
4. **"verified by its CID"**: `STATIC-PROFILE.md` intro and §1.4. Only SHA-256 is checked; no multihash code exists.
5. **CSS `url()`**: `STATIC-PROFILE.md` says site-local `url()` is allowed in general; B `rs/static_render.rs:1833` drops any declaration with `url(` outside `@font-face`.
6. **`list-style`**: handled by code (B `rs/static_render.rs:3012`), not listed in `STATIC-PROFILE.md`.
7. **`sanitize.rs` constants**: depth 32 and 128 KiB data images there belong to the RichText/Markdown path, not the static renderer (B `rs/sanitize.rs:1`, `:23`, `:36`); §7 uses `static_render.rs` values.
8. **README.md / DESIGN.md**: describe the older loopback/iframe/manifest build (`<iframe sandbox>`, CSP in the browser, "≤ 78 KB" pages). Nothing normative is taken from them.
9. **`site/style.css` header** says the Names Browser ignores `overflow-x`; the core does parse `overflow-x`, but only for the hidden-content test (B `rs/static_render.rs:3083`, `:4406`). The statement holds for layout.

### Not confirmed

- Gateway handling of an image with wrong magic bytes: stated only as "hash-checked; Content-Type from an extension allowlist" (R §7). Not traced in G.
- "The text is kept, without a link" for a removed fragment-only link: inferred from B `rs/static_render.rs:4755` (link dropped when `resolve_safe_link` returns `None`); not run.
- No Rust or QML was run for these pages.

## Sources for §8 Gateways and §9 Publishing

Checked 2026-11-27 against the round-3 gateway source in
`/private/tmp/claude-501/-Users-jef-logos/5084a9c3-8788-4b77-a3dc-7427e0f50e65/scratchpad/gwdeploy3/`.
Paths below are relative to that folder (`lns-gateway/…`, `lns-browser/…`). Line numbers are from `grep -n` on that copy.

Other sources: `~/logos/gateway-review/neon-job/DEPLOYMENT.md` (live Cloudflare setup), `~/logos/lns-security-report/LNS-WEB-SECURITY-REPORT.md` §4b (G7 shared domain, G35 no edge rate limit) and §7 (trust model), memory note `lns-sites-design.md` (≈250k LEZ profile update; on-chain page ≈185 LEZ/byte, which `names/` §4.5.1 states as "185 to 220").

### §8 Gateways

| Claim on the page | Source |
|---|---|
| MUST verify before sending: whole blob hashed, 502 on mismatch | `lns-gateway/serve.mjs:865` `downloadVerified`, `:896` ("Content SHA-256 did not match its pinned hash."); `lns-gateway/storage.mjs:360` (hash check after full read) |
| MUST refuse entries with no SHA-256 | `serve.mjs:906` ("missing a valid pinned SHA-256"); `serve.mjs:1787` `requireSha256: true` |
| MUST NOT run scripts | `lns-gateway/sanitize.mjs:59` `DROP_WITH_BODY` (script, iframe, object, …); `sanitize.mjs:21` `GATEWAY_HTTP_CSP` with `script-src 'none'` |
| MUST show user site (banner) | `sanitize.mjs:1311` `buildHeaderBar`; `:1300` banner text "User site: lns://… · verified … · from …"; `:1306` "Open in LNS Browser" |
| Domain setting `GATEWAY_DOMAIN`, default `nameswallet.app` | `lns-gateway/gateway-config.mjs:7` |
| Host parsing: length > 260 refused | `lns-gateway/reserved.mjs:159` |
| Host parsing: control chars, space, `/ \ ? # @ [ ]` refused | `reserved.mjs:162` |
| Port 1–65535 allowed and dropped | `reserved.mjs:173` and following lines |
| Apex refused | `reserved.mjs:189` |
| Multi-level refused | `reserved.mjs:202` |
| Punycode `xn--` refused | `reserved.mjs:139`, `:204` |
| Label must be a valid LNS name, 1–32 chars `a-z0-9-`, no leading/trailing `-` | `reserved.mjs:208`; regex `lns-browser/basecamp/qml/logic.mjs:5` `NAME_RE` |
| Reserved labels refused | `reserved.mjs:211` |
| 101 reserved labels: 38 infra, 21 trust/auth/abuse, 41 phishing lures, 1 (`lez`) | `reserved.mjs:8`, `:49`, `:75`, `:122`, set at `:126`; size checked with `node -e 'import("./reserved.mjs").then(m=>console.log(m.RESERVED_LABELS.size))'` → 101 |
| Main-site words (wallet, explorer…) not reserved because locked in LNS | comment at `reserved.mjs:119`–`121` |
| Host refusal 404 "No LNS site is served at this host." | `serve.mjs:1591` |
| GET/HEAD only, 405 with `Allow: GET, HEAD` | `serve.mjs:1578`, `:1581` |
| `POST /_admin/invalidate` loopback + token only | `serve.mjs:1518`–`1521`; token compare via `tokensEqual` |
| Canonical path only, else 404 "Invalid path" | `serve.mjs:159` `isCanonicalRequestPath`, `:1607` |
| `/_imm/<64 lowercase hex>/<filename>` | `serve.mjs:80` `IMM_PATH_RE`; exact filename `:1678` |
| Blocklist by name before record lookup → 451 | `serve.mjs:1618` |
| Not-found 404 "LNS name … was not found." | `serve.mjs:1635` |
| `gateway=off` → 404 | `serve.mjs:1644` |
| `gateway.index=on` → no `X-Robots-Tag` | `serve.mjs:1656`; header set at `serve.mjs:479` |
| `cid` without valid `cid.sha256` → 502 | `serve.mjs:1072` |
| Root hash blocklisted → 451 | `serve.mjs:1076` |
| Root list/manifest cap 2 MiB | `serve.mjs:65` `MAX_LINKS_OR_MANIFEST_BYTES` |
| On-chain page cap 80 KiB | `serve.mjs:64`, check at `:1213` |
| On-chain root list < 10,240 bytes | `serve.mjs:1240` (`MAX_ONCHAIN_LINKS_BYTES` from `links.mjs`) |
| Single-file root must be HTML or plain text, else 415 | `serve.mjs:1151` |
| Plain text wrapped in minimal HTML | `serve.mjs:529` `wrapPlainTextAsHtml` |
| "does not have a published website yet" | `serve.mjs:1662` |
| Storage timeout → 504 and 30 s cooldown | `serve.mjs:879`; default `gateway-config.mjs:323` |
| Content-Type from extension allowlist only | `serve.mjs:89` `SERVED_TYPES`, `:141` `servedTypeForPath` |
| `.js`/`.mjs` as `text/plain`, attachment | `serve.mjs:105`; download flag `:153`; `Content-Disposition` `:1459` |
| Binary download extensions (lgx, wasm, zip, tar, gz, tgz, xz, bz2, bin, dmg, deb, rpm, appimage, exe, msi, apk, pdf) | `lns-browser/basecamp/qml/logic.mjs:1687`–`1689` `isBinaryDownloadPath` |
| Refused 415: .xhtml .xht .xml .xsl .xslt .shtml .svgz .mhtml .mht | `sanitize.mjs:37` `REFUSED_ACTIVE_EXTENSIONS`; `serve.mjs:516` |
| `lns://bob/x` → `https://bob.<domain>/x`; same name stays local | `sanitize.mjs:185` `rewriteHref`; subdomain rewrite at `sanitize.mjs:208` |
| Gateway writes the page frame; banner first child of `<body>` | `sanitize.mjs:1769` `sanitizeHtml`, comment `:1767` |
| Protecting stylesheet | `sanitize.mjs:1288` `buildProtectStyle` |
| Short hash = first 12 hex digits | `sanitize.mjs:1221`–`1223` `shortHash` |
| Page z-index clamped below banner (2147483000 vs 2147483647) | `sanitize.mjs:328`, `:329` |
| Top-layer attributes removed | `sanitize.mjs:88` |
| No `<meta http-equiv>` | `sanitize.mjs:76` |
| HTML CSP value incl. `sandbox allow-downloads` | `sanitize.mjs:21`–`34` |
| SVG CSP | `serve.mjs:69` |
| Other files CSP | `serve.mjs:68` |
| nosniff, no-referrer, X-Frame-Options DENY, COOP, Permissions-Policy | `serve.mjs:471` `applySecurityHeaders`; policy `serve.mjs:66` |
| ACAO `*` on CSS, images, fonts, media only | `serve.mjs:119` `CORS_ASSET_EXTENSIONS`, `:482` |
| Never `Set-Cookie` | `serve.mjs:471` (no cookie header anywhere); test `lns-gateway/test/subdomains.test.mjs:251` |
| Cache-Control values (short, immutable, 404, 451, no-store) | `serve.mjs:72`–`76` |
| `/_imm/` 404 is `no-store` | `serve.mjs:1678` block |
| ETag from SHA-256; HTML ETag from root + page; `-s3` suffix | `serve.mjs:1846`–`1849` (route 3); `:1397`; revision `sanitize.mjs:323` |
| `If-None-Match` → 304 | `serve.mjs:1403` |
| Record cached 60 s | `gateway-config.mjs:220` |
| Stale record on RPC failure up to 24 h | `gateway-config.mjs:226`; used at `serve.mjs:1054` |
| Old `/_imm/` files kept 10 min after a new root | `gateway-config.mjs:286`; `serve.mjs:1000` |
| CDN HTML 120 s (`s-maxage=120`) | `serve.mjs:73` |
| Publish purge: origin invalidate first, then CDN; no-op without settings | `lns-gateway/purge.mjs:4`, `:56`; `GATEWAY.md` §6 |
| Abuse URL default `https://<domain>/abuse`, override `GATEWAY_ABUSE_URL` | `gateway-config.mjs:131` |
| Abuse link carries name (and short root on pages) | `serve.mjs:446` `appendNameToAbuseUrl`; `sanitize.mjs:1226` `appendAbuseParams` |
| Blocklist parts `names`, `roots`, `blobs` | `lns-gateway/blocklist.mjs:9`; `:271` `isNameBlocked`, `:277` `isHashBlocked` |
| Blocked folder hash removes files below it | `serve.mjs:1689` (`immFolderBlocked`) and route-3 folder check |
| Reload within ~1 s, or on SIGHUP | `serve.mjs:578` (`blocklistRecheckMs = 1000`), `:2059` |
| On new block entry: drop caches, purge CDN if token set | `serve.mjs:683` `handleBlocklistChange`, `:740` |
| Argon2id 64 MiB | `lns-gateway/derive.mjs:19`–`21` (`m: 65536` KiB) |
| Known-names index on disk | `lns-gateway/flood.mjs:354` `FloodGuard`, `:362` `knownNamesPath` |
| 2 derivations at once, 16 waiting → 503 "Gateway busy" | `gateway-config.mjs:184`, `:190`; `serve.mjs:1978` |
| Unknown-name RPC 20/s | `gateway-config.mjs:196` |
| Negative cache 5 min, 50,000 | `gateway-config.mjs:214`, `:208` |
| Storage 8 at once, 2 per site, queues 256/16, round robin | `serve.mjs:189`–`190`; `gateway-config.mjs:293`, `:299`, `:305`, `:311` |
| 10 MiB inline, 25 MiB download | `gateway-config.mjs:8`, `:9` |
| 413 "Open it in LNS Browser instead." | `serve.mjs:819` |
| Shared downloads | `serve.mjs:801` `inflightBlobs` |
| Storage timeout 10 s | `gateway-config.mjs:280` |
| Whole request 30 s | `gateway-config.mjs:317`; `serve.mjs:2038` |
| CDN ignores query string; WAF drops non-GET/HEAD, xn--, nested hosts, scanner paths; no edge rate limit on site hosts | `DEPLOYMENT.md` lines 6–8; security report §4b G35 |
| Shared domain, no PSL entry: accepted limit (G7); no edge rate limit (G35) | security report §4b G7, G35; `GATEWAY.md` §7 step 8 |
| Single-file root accepted as HTML/plain text by sniffing or on-chain type | `serve.mjs:1147` (`sniffContentType`); on-chain branch `serve.mjs:1240`–`1265` |
| Status pages carry no ETag; `GatewayError` default `no-store` | `serve.mjs:486` `sendStatusPage`; `serve.mjs:307` |
| Known-names index only when `GATEWAY_KNOWN_NAMES_FILE` is set; deployment sets it | `GATEWAY.md:33`; `DEPLOYMENT.md` lines 3–4 |
| RPC trust pointers | `site/verification/` §4.11, `site/security/` §8.3.2, §8.4, §8.5.3 |
| RPC trust; operator and Cloudflare trust | security report §7 "Gateway visitor" |

### §9 Publishing

| Claim on the page | Source |
|---|---|
| Command and flags | `lns-gateway/README.md:106`, flags `:143`–`150` |
| Node 24+, no npm deps | `README.md:9`–`10` |
| Never reads/prints/passes keys | `README.md:126` |
| Hashes computed locally (files, lists) | `lns-gateway/publish.mjs:156`, `:539` |
| One `names profile` call with `--cid`, `cid.sha256`, `cid.type=links`, `--avatar` | `lns-gateway/single-publish.mjs:84` `buildNamesProfileArgs` |
| Upload (step 2) before sign (step 5) | `single-publish.mjs:1239`, `:1580` |
| `lns.json` fields | `single-publish.mjs` config loader (`name` :137–141, `folder` :143, `exclude` :149, `storage`/`rpc`/`registry`/`names`/`https`/`title`/`icon` following lines, `lns` :193–254, limits :272–274); `README.md:115`–`130` |
| `https.url`/`https.command` required unless `--lns-only` | `single-publish.mjs:1087`, `:1090` |
| Defaults `rpc` and `registry` | `lns-gateway/derive.mjs:43`, `:44` |
| Default `names` = `names` | `single-publish.mjs:170` (`parsed.names ?? "names"`) |
| `/api/storage/v1` appended | `README.md:123` (`normalizeStorageApiUrl`) |
| Exclude: globs `* ** ?`, trailing `/` = folders only | `publish.mjs:38` `globToRegExp`, `:72` `compileExcludeMatcher` |
| `.well-known/` and dotfiles never in LNS tree | `publish.mjs:89`; `single-publish.mjs:475` |
| Empty folders skipped | `publish.mjs:110` (comment on the scanner) |
| Symlinks refused | `single-publish.mjs:490` |
| Limits 2,000 files, 200 MiB, 100 MiB per file | `single-publish.mjs:50`–`52`; `storage.mjs:12` |
| Six steps | `single-publish.mjs:1107`, `:1239`, `:1435`, `:1487`, `:1580`, `:1758` |
| "shows without its scripts on LNS" warning | `single-publish.mjs:559` |
| `--strict` stops at step 1 | `single-publish.mjs:1178` |
| Proof file path and fields | `single-publish.mjs:48`; `README.md:136` |
| https skipped when unchanged and remote proof matches | `single-publish.mjs:1496` |
| `https.command` env `LNS_ROOT_CID`, `LNS_ROOT_SHA256` | `single-publish.mjs:1521` |
| Fee estimate "~250,000 LEZ" | `single-publish.mjs:49` |
| Sign skipped if root, type and avatar match | `single-publish.mjs:1594` |
| Refuses to sign non-interactively without `--yes` | `single-publish.mjs:816` |
| Purge after successful sign | `single-publish.mjs:1734` |
| Stops before signing if `https.command` fails | `README.md:255` |
| Failure table | `README.md:247`–`260` |
| Previous tree read up to 50,000 files and folders | `publish.mjs:339`–`340` |
| Icon: PNG/JPEG/GIF/WebP; .svg and .ico refused | `lns-gateway/icon.mjs:187`, `:194` |
| Icon ≤ 12 KiB, ≤ 256×256 | `icon.mjs:10`, `:11` |
| Fallback: root `index.html` icon link, then `favicon.png` | `icon.mjs:501` (doc comment), `:668` |
| Example error text "…is 31 KB; the avatar limit is 12 KB: use a 64x64 PNG" | `README.md:172` |
| `lns.replace` runs with `LNS_NAME`, `LNS_RPC` | `single-publish.mjs:1289`–`1293` |
| `lns.replace` and `https.command` both through a shell | `single-publish.mjs:1260`, `:1530` (`defaultExecShellCommand`), `:737` (`shell: true`) |
| `names` CLI started without a shell | `single-publish.mjs:784` (`shell: false`) |
| On-chain page cost 185–220 LEZ/byte | `site/names/index.html` §4.5.1; memory `lns-sites-design.md` |
| Worked example (alice) | `site/appendix/index.html` Appendix C |
| nameswallet example `lns.json` | `README.md:205`–`228` |
| Strict dry-run of this site: no warnings | run 2026-11-27: `node …/lns.mjs publish --lns-only --dry-run --strict` → 11 files, 10 folders, no warnings |

## Sources for sections 2, 10 and 11

Written 2026-11-27. Short names used below:

- **REPORT** = `~/logos/lns-security-report/LNS-WEB-SECURITY-REPORT.md` (2026-11-27), read in full.
- **BR** = `~/logos/lns-browser-fix3/lns-browser/` at commit `4a3c32a` (checked with `git log -1`).
- **GW** = `/private/tmp/claude-501/-Users-jef-logos/5084a9c3-8788-4b77-a3dc-7427e0f50e65/scratchpad/gwdeploy3/lns-gateway/` (round-3 gateway source; temp folder, no repo).
- **OLD** = the old "Reviews, newest first" text. The old `site/index.html` had already been replaced when I started; the only copy found is `/private/tmp/claude-501/-Users-jef-logos/5084a9c3-8788-4b77-a3dc-7427e0f50e65/scratchpad/webguide/gw-out/index.html` (line 80 onward).
- **GRC** = `~/logos/gateway-recheck/neon-job/RECHECK.md`.
- **LIVE** = public GET requests I made on 2026-11-27.

### §10 Security considerations (`site/security/index.html`)

| Claim | Source |
|---|---|
| Threat list (hostile site, RPC, Storage peer, gateway/CDN, phishing) | REPORT §7; SR1 header "Threat model: hostile site content, hostile Logos Storage node/peers, and hostile LEZ RPC" (`~/logos/lns-security-review/neon-job/SECURITY-REVIEW.md`) |
| Cloudflare ends TLS for the gateway | REPORT §7; LIVE: `curl -sI https://web.nameswallet.app/` shows `server: cloudflare`, `cf-ray` |
| 8.2.1 SHA-256 check, `finalize_staged_download`, `requireSha256: true` | REPORT B6, §7; BR `basecamp-module/rust-lib/src/lib.rs:162` (`finalize_staged_download` doc comment); format page §3.5.1 (`serve.mjs` `requireSha256: true`) |
| Browser caches keyed by SHA-256 (scoped to the browser), `put_verified`, `<sha256>.<ext>` | REPORT B10; BR `basecamp-module/rust-lib/src/cache.rs:6-10` |
| Gateway `/_imm/<sha256>/<name>` lowercase, exact basename | REPORT G5 |
| On-chain pages and icons come with the record via RPC, not hash-pinned | REPORT §9 claim 4 true wording |
| 8.2.2 no page code; plain-text page text; unpinned subresources refused | REPORT B1, B11, claims table §9 |
| Gateway CSP values (`script-src 'none'`, `connect-src 'none'`, `form-action 'none'`, `sandbox`) | GW `sanitize.mjs:21` `GATEWAY_HTTP_CSP`; GW `serve.mjs:471-483` `applySecurityHeaders`; LIVE header on web.nameswallet.app |
| `.js` as plain-text attachment | REPORT G16 |
| 8.2.3 caps (4096 px, 16 MP, 64 MP, 2048-byte URL, depth 32, linear CSS/SVG, 1 MiB bodies) | REPORT B3–B5, B9, B16, G1, G4, G10, G18; format page §3.7.2 (depth 32) |
| Gateway byte caps: RPC 1 MiB, list 2 MiB, on-chain page 80 KiB, Storage file 100 MiB | GW `derive.mjs:545` `MAX_RPC_RESPONSE_BYTES`; `serve.mjs:64-65`; `storage.mjs:12` `MAX_FETCH_BYTES` |
| Download limiter 8 global / 2 per site | GW `serve.mjs:181-190` `DownloadLimiter` defaults `maxGlobal = 8, maxPerSite = 2` |
| 8.2.4 BiDi stripping, `clean_display_text`, `sanitizeDisplayText`, bio | REPORT B19, B29 |
| Badge reset; older version only under own name (`extractSiteInfo`) | REPORT B7, B20 |
| Download confirmation, HTTPS-only outside links, fonts | REPORT B6, B8, B12, B13 |
| Banner first, gateway writes the frame | REPORT G19–G21 |
| 8.2.5 one RPC, `validateSequencerUrl`, `redirect: "error"`, caps | REPORT G4; GW `gateway-config.mjs:68-71` comment; GRC #5 |
| 8.3 trust lists (browser user, gateway visitor, publisher) | REPORT §7 |
| Browser still has operator + Cloudflare in the record path with the default RPC | REPORT §7 (default RPC `lez.nameswallet.app` behind Cloudflare, run by the gateway operator) |
| `lns publish` never reads keys | OLD ("lns publish never reads your keys"); REPORT §7 "Your wallet and names CLI sign the record update" |
| `https.command` through a shell | REPORT §7; GW `single-publish.mjs:733-737` `spawn(command, { shell: true })` |
| Default RPC `lez.nameswallet.app` behind Cloudflare | REPORT §7; `~/logos/lns-web-site/lns.json` `rpc` |
| 8.4 RPC forgery; key from public name; no state proof or signature; remembered as older version | REPORT X1, §1, §8 item 1; GRC #3; GW `derive.mjs:15-31` (fixed salt and domains) |
| X1 is an "accepted limit" (not among the 6 open) | REPORT §4d, §4e |
| Fix = state proofs (light client) or owner-signed records | REPORT §1, §8 item 1 |
| Sealed record opens and belongs to the name | Overview `site/index.html` §1.3 step 3 |
| 8.5.1 CID format only (`is_valid_cid`) | REPORT X2; BR `basecamp-module/rust-lib/src/storage.rs:46-48` |
| 8.5.2 G35 no rate limit; origin limits; B27 ~2× image budget, 16 MP / 2048 px; full fix = shared budget | REPORT G35, B27, §5 |
| 8.5.3 shared domain, no PSL, no Set-Cookie, null origin | REPORT G7; LIVE: CSP `sandbox allow-downloads`, no `Set-Cookie` on web.nameswallet.app |
| 8.5.4 reserved labels: 41 lure labels incl. update/docs/beta; `xn--` refused; trust words | GW `reserved.mjs` (`PHISHING_LURE_LABELS` has 41 entries; `support`, `login`, `verify`, `official` in the trust list; `isReservedLabel` refuses `xn--`); LIVE: `update`, `docs`, `beta`, `airdrop` give "No LNS site is served at this host", an unknown name gives "LNS name … was not found" |
| LNS names `a-z 0-9 -` | Overview `site/index.html` glossary (section 2.1) |
| Abuse reporting, gateway blocklist | footer; REPORT G11; TOC §8.8 |
| 8.5.5 P6 | REPORT P6 |
| 8.5.6 X4 WebKit on GitHub; core tied by one string; B31 | REPORT X4, §2, §10, B31 |
| 8.6 claims wording | REPORT §9 table (true wording for 0.4.6), "zero external network leaks" from §9 contradictions |
| 8.7 next steps | REPORT §8 |

### §2 Privacy considerations (`site/privacy/index.html`)

| Claim | Source |
|---|---|
| Chain never sees the name; Argon2id derivation | Overview §1.3 step 2; GW `derive.mjs:15-31` |
| One fixed salt (`DERIVE_SALT = "logos-names/v5"`) | GW `derive.mjs:18` |
| RPC lookup live on every page load and link click | REPORT X3; BR `basecamp/qml/Main.qml:1489` `callNamesWithRetry("resolve", …)` |
| X3 open; fix = light client or private lookups | REPORT X3 (open, architectural). The "private lookups" option is my wording of the general fix, not from the report |
| Default RPC same operator, behind Cloudflare | REPORT §7 |
| Private, non-advertising Storage downloads | BR `Main.qml:2931` `storage_download_chunks` args `[cid, "false", "65536", "true", "false"]` matching `lib.rs:151-157` (`local`, `chunk_size`, `is_private`, `advertise`); REPORT B11 |
| Seed peer: used only when no own peers and toggle on; same node as gateway; sees IP and files | BR `lib.rs:619-640` (`DEFAULT_STORAGE_SEED_PEER`, `effective_storage_peers`, `DEFAULT_SEED_PEER_PRIVACY_NOTE`); REPORT B23, §7 |
| Off until settings load; stays off if unreadable | BR `Main.qml:86` (`useDefaultSeedPeer: false`), `:1544`, `:1550`; REPORT B28, §5 N2 |
| 5-minute refresh | REPORT B23 (`logic.mjs:66`) |
| Second seed operator as fix | REPORT §8 item 5 |
| Gateway: no per-request log in code | grep of all gateway server modules 2026-11-27: `console.*` only in `serve.mjs` (purge errors, one startup line `:2073`), `flood.mjs` and `blocklist.mjs` (error loggers) |
| RPC and Storage see the gateway, not the visitor | GW architecture: lookups made by `serve.mjs`/`derive.mjs` from the gateway host |
| `KnownNamesIndex` on disk | GW `flood.mjs:5`, `:210` |
| No cookies, `Referrer-Policy: no-referrer`, `Permissions-Policy`, CSP `'self'` + `data:` | GW `serve.mjs:66-67` (`PERMISSIONS_POLICY`), `:471-483`; GW `sanitize.mjs:21-24`; LIVE headers |
| Private state files 0600/0700, atomic | REPORT B22; BR `lib.rs:644` `write_private_file_atomic` |
| Clear history scope and leftovers (Back/Forward, Recent downloads, Storage node data); Favorites' cached files (B30) | REPORT B22, B30; BR `lib.rs:1089`, `:3174` |
| Publisher: hashes on your machine | REPORT §7 (`publish.mjs:156`, `:539`) |
| Published tree is public; old files stay while held | Follows from the format (every list names every entry, `site/format/index.html` §5.1) and from content addressing; not a code claim |
| CSS can pick which own files load | Follows from content profile media queries (TOC §7.6) plus "unpinned subresources refused" (REPORT B11); my inference, stated as a small channel |
| Outside links need confirmation | REPORT §7, B8 |

### §11 Reviews (`site/reviews/index.html`)

| Claim | Source |
|---|---|
| AI reviewers (Gemini or Claude), separate fix sessions, tests and later review, not a paid audit | OLD intro paragraph; REPORT header "This is not a professional audit. All earlier reviews were done by AI models." |
| Totals 85 / 71 / 4 / 6 / 3 / 1; 57 verified + 14 fixer-tests only (all gateway) | REPORT §1, §4e |
| Lists of partly / open / accepted items | REPORT §4a–4d status columns |
| Ten labels free at the check, now reserved and live (all ten curled: update, updates, release, releases, storage, docs, files, staging, blog, beta) | REPORT §3 item 5 and G8 (the ten); GW `reserved.mjs` (now includes them); LIVE checks above. **The report's counts were not changed**: G8 is still counted as "partly" in the 85 |
| Tests 55/55 and 87/87 | REPORT §6; re-run by me 2026-11-27: `node --test lns-browser/basecamp/logic.test.mjs` (BR repo root) → 55 pass; `node --test test/*.test.mjs` (GW) → 87 pass |
| Rust tests not re-run; 68 last reported | REPORT §6 |
| Entry: Consolidated check | OLD; REPORT §1, §2 (hash and string evidence), §6 (replays), §9, X4 |
| Entry: Gateway round 3 (banner, SVG/CSS, comments and character references, 2 of 8, cooldown, entry limits) | OLD; REPORT G18–G28 |
| "31 labels in round 3, 10 more after, 41 in all" | REPORT §2 row "31 look-alike labels reserved today", §3 item 5; GW `reserved.mjs` count. **OLD said "41 more" for round 3; I corrected it** |
| Entry: Independent re-check (17 findings: 12 / 3 / 2; 11 new; round 3 closed all) | OLD; GRC table rows 1–17 (FIXED 1,2,4,5,6,10,11,12,13,14,16,17; PARTLY 7,9,15; NOT FIXED deliberately 3,8) and "New Problems" section; REPORT G18–G28 |
| Entry: Gateway round 2 | OLD; REPORT G10, G11, G13, G16 |
| Entry: Gateway first review and round 1 | OLD; REPORT G1–G6, G9 |
| Entry: Names Browser round 3 | OLD; REPORT B19–B29 |
| Entry: Browser re-check and round 2 | OLD; REPORT B6, B12, B17, B18 |
| Entry: Browser first review | OLD; REPORT B1–B16 |
| Entry: Round 4 review (18 of 19) | OLD; REPORT B32–B39, G29–G34, P1–P5 (B39 superseded) |
| Dates | OLD, kept as written |

### Checks run

- Every `href` in the three pages points to `../`, `../style.css` or one of the allowed section folders.
- `node …/lns-gateway/lns.mjs publish --lns-only --dry-run --strict` in `~/logos/lns-web-site`: no warnings (9 files, 8 folders).
- Scan for private details (seed peer IP and peer ID, machine names, scratchpad paths): none in the pages.

- Finding IDs in the pages are row labels of REPORT, which is not public; the status lines say so.

## Review pass (2026-11-27)

### New claims and corrections

| Page & section | Claim or fix | Source |
|---|---|---|
| Overview (`site/index.html`) Status, §1.4, §1.5, §1.6 | How to view a site: Names Browser 0.4.6 / core 0.3.6 from `nameswallet.app/browser`, Basecamp app, `lns://alice` / `alice/docs/intro.html`, or ordinary browsers via `https://alice.nameswallet.app/` (§8.12). | `src/notes/LNS-WEB-SECURITY-REPORT.md` §1–§2; `src/names-browser/basecamp-module/rust-lib/src/links.rs:264`; `src/names-browser/basecamp/qml/logic.mjs:570`; `src/gateway/GATEWAY.md` |
| Overview Status, §1.6 | LEZ 0.4.0 is released; registry moves to it in a new deployment with 5-minute public wait (`CommitPublic`). Earlier WebKit line 0.3.0 / core 0.2.0 is superseded and not covered. | `src/notes/lns-next-registry-model.md`; `src/registry/core-lib.rs:58-63`; `src/notes/LNS-WEB-SECURITY-REPORT.md` X4 |
| §4.1 (`site/names/index.html`) | Normalisation removes `lns://` as well as `lns:`. | `src/names-browser/basecamp/qml/logic.mjs:476` `normalizeName`; `src/names-browser/basecamp-module/rust-lib/src/links.rs:283` `parse_url` |
| §4.1, §8.2 | Subnames (`blog.alice`) not supported (no dots in registry). Non-normative paths forward: folders (`alice/blog`), parent record entries, registry subnames (needs registry change + proof for private holders), and gateway single-label dash form (`blog--alice`) because two-level wildcard TLS (`*.*.nameswallet.app`) is a paid Cloudflare feature (Advanced Certificate Manager) while Universal SSL covers one level (`*.nameswallet.app`). | `src/registry/SPEC.md` §2; `src/gateway/serve.mjs` `extractNameFromHost`; `src/notes/PLAN-SUBDOMAINS.md`; `src/notes/lns-gateway-subdomains.md`; `JOB.md` item 3 (non-normative options) |
| §4.3, §4.8, §4.9, B.1 | Deposit mode (`MODE_DEPOSIT = 1`, `expires = u64::MAX`, refundable via `Release`, transferable via `Transfer`, never expires) vs fee mode (`MODE_FEE = 0`, 30-day grace `GRACE_MS`). | `src/registry/core-lib.rs:73-77, 170-185, 898-950`; `src/registry/SPEC.md` §6, §8; `src/notes/lns-next-registry-model.md` |
| §4.4 | LNS web reads only 8 text keys (`cid`, `cid.sha256`, `cid.type`, `avatar`, `display`, `bio`, `gateway`, `gateway.index`); neither browser nor gateway follows `forward` for websites. Missing `cid.type=links` caps Basecamp Storage root fetch at 512 KiB instead of 2 MiB. | `src/registry/SPEC.md` §7; `src/names-browser/basecamp/qml/logic.mjs` `extractSiteInfo`; `src/names-browser/basecamp/qml/Main.qml:1903`; `src/gateway/serve.mjs` `loadSiteRoot` |
| §4.5, §4.5.1 | On-chain page: LEZ caps actor data at 100 KiB, 96 KiB fails default wallet gas, so registry caps sealed page at 80 KiB (`MAX_SEALED_PAGE_LEN = 81_920`, ~78 KB HTML); ~185 LEZ/byte/write (185–220 measured across 5–78 KB); fetched straight from RPC (`getAccountView`); gateway accepts only HTML/plain text (else 415) and caps at 80 KiB. | `src/registry/core-lib.rs:116`; `src/registry/SPEC.md` §5; `src/notes/lns-sites-design.md`; `src/gateway/serve.mjs:65, 1118-1155` |
| §4.6, §9.6, B.3 | Avatar size limits reconciled from code: chain checks only whole sealed record (12,288 B `MAX_SEALED_RECORD_LEN`); Names Browser caps `avatar` `data:` URL string at 12,288 B (~9 KiB raw after base64); `lns publish` (`icon.mjs:289`) checks raw file bytes ≤ 12,288 B (so 9–12 KiB raw passes `lns publish` but fails browser/record). Contradiction with `seal` `validate_profile` 512 B preserved as `.gap`. | `src/registry/core-lib.rs:115`; `src/registry/SPEC.md` §5, §7; `src/names-browser/basecamp/qml/logic.mjs:620`; `src/names-browser/basecamp-module/rust-lib/src/cache.rs:622`; `src/gateway/icon.mjs:289` |
| §4.7, §6.2.2, §7.3 | `cid://` addresses: `parse_url` (`links.rs:264`) and `parseUrl` (`logic.mjs:570`) parse `cid://<cid>[/path]`, and `resolve_safe_link` (`sanitize.rs:572`) keeps `cid://` links, but Names Browser 0.4.6 refuses to open bare `cid://` URLs at navigation (`Main.qml:1762-1772`, `lib.rs:1810, 2199`) because nothing pins SHA-256 and CID multihash is never checked (`storage.rs:46`). Subresources with `cid://` are refused by Names Browser (`lib.rs:1283`) and resolved by gateway (`serve.mjs:1342`) only if CID appears with pinned SHA-256 in root list, current folder list, or manifest. | `src/names-browser/basecamp-module/rust-lib/src/links.rs:264`; `src/names-browser/basecamp/qml/logic.mjs:570`; `src/names-browser/basecamp-module/rust-lib/src/sanitize.rs:572`; `src/names-browser/basecamp/qml/Main.qml:1762-1772`; `src/names-browser/basecamp-module/rust-lib/src/lib.rs:1283, 1810, 2199`; `src/names-browser/basecamp-module/rust-lib/src/storage.rs:46`; `src/gateway/serve.mjs:1342` |
| §4.9, B.1 | Commit-reveal front-running protection (`MAX_COMMIT_AGE_MS = 24 h`), waits (`Commit`: `TIME_WINDOW_MS = 10 min`, `MIN_COMMIT_AGE_MS = 15 min`; `CommitPublic`: `PUBLIC_TIME_WINDOW_MS = 1 min`, `PUBLIC_MIN_COMMIT_AGE_MS = 5 min`; rc3 uses 15 min for all, next LEZ 0.4.0 deployment uses 5 min for public / 15 min for private), locked 1–4 char (1,823,508) + 21,718 reserved = 1,845,226 names in `SHORTLIST_ROOT` (admin registers no-deposit and transfers; 61 MB `shortlist.bin`), private vs public holders (private updates take minutes for local proof; 45-min Names module timeout; not yet run on LEZ 0.4). | `src/registry/core-lib.rs:55-68, 697-730`; `src/registry/SPEC.md` §8, §10; `src/notes/lns-next-registry-model.md`; `src/notes/lns-v5-decisions.md` |
| §5.11 | Logos Storage: v0.5.3 `logos.test`, `/api/storage/v1` endpoints, Basecamp `storage_module`, never port 8080; `/debug/info` check refusing `STANDIN_SEED_PEER_ID`, bare MIME + 422/415 `octet-stream` fallback, 30-day default TTL, never `--block-ttl=0`; no storage rent/marketplace yet (reachable only while a node holds it; our node with long TTL and 40 GiB quota); built-in seed peer; browser 6 retries (2 s–30 s backoff; 60 s/30 s/25 s timeouts) and gateway 504 (30 s cooldown) / 502; upstream `#1556` discovery workarounds (patched `storage_module`, custom/seed peers, gateway `localFirst` 2 s/10 s). | `src/notes/logos-storage-node-m2.md`; `src/notes/lns-sites-design.md`; `src/gateway/storage.mjs`; `src/names-browser/basecamp-module/rust-lib/src/storage.rs`; `src/names-browser/basecamp/qml/logic.mjs:100-140`; `src/gateway/serve.mjs` |
| §6.4, §7.7, §7.9, §7.10.2, B.4 | **Font bug fixed:** Names Browser CSS parser accepts `data:font/ttf`, `otf`, `woff`, `woff2`, `application/x-font-ttf`, `application/font-woff`, but `sanitize_and_isolate_font` (`cache.rs`) rejects WOFF/WOFF2 and only loads raw TTF/OTF SFNT files (also rejecting reserved system/chrome family names and rewriting `name` table to `lns-<sha12>`). Gateway serves `.ttf`, `.otf`, `.woff`, `.woff2`. | `src/names-browser/basecamp-module/rust-lib/src/static_render.rs:1928-1935`; `src/names-browser/basecamp-module/rust-lib/src/cache.rs:59, 178-187, 340-349, 1178-1183`; `src/gateway/serve.mjs:107-110` |
| §7.8.2, §7.9, B.4 | SVG rejection also drops `url(http`, `url(data`, and `on*=` handlers; allows `xmlns:xlink`; caps `defs` at 128 and polygon tokens at 4,096. CSS value nesting (`calc`/`repeat`/`color-mix`) capped at 8 (`MAX_CSS_VALUE_DEPTH`). | `src/names-browser/basecamp-module/rust-lib/src/sanitize.rs:1047, 1104-1128, 1634`; `src/names-browser/basecamp/qml/logic.mjs:27-28`; `src/names-browser/basecamp-module/rust-lib/src/static_render.rs:36` |
| §8.5.2 | **Gateway sanitizer contradiction fixed:** replaced "same static profile as the Names Browser (section 7)" with enforcing §7.1.1 script-free/self-contained rules while letting ordinary browsers render standard HTML/CSS outside the browser's rendering subset (§7.10.1). | `src/gateway/sanitize.mjs`; `spec/site/profile/index.html` §7.10.1 |
| §8.7, §8.8 | Owner removal (`gateway=off` or clearing record, ~3 min cache propagation or abuse contact for urgent purge), static `/abuse` page with no backend form, blocklist JSON/line-text format and 10-second grace window on transient missing/invalid file (`blocklist.mjs`), local Storage deletion note. | `src/gateway/blocklist.mjs`; `src/gateway/GATEWAY.md`; `src/notes/PLAN-SUBDOMAINS.md`; `src/notes/lns-gateway-subdomains.md` |
| §8.9, B.3 | Gateway origin limits expanded: RPC 5 s timeout, Storage 2 s local / 10 s network timeout, 256 max HTTP connections, memory cache caps (4,096 site records, 4,096 derived keys, 2,000 folder lists / 16 MiB, 64 MiB blobs, 4,096 / 32 MiB renders). | `src/gateway/serve.mjs:46-95`; `src/gateway/derive.mjs` |
| §8.10 (new; old §8.10→§8.11, §8.11→§8.12) | Gateway deployment and cost on Cloudflare: wildcard DNS `*.nameswallet.app`, separate static apex `nameswallet.app` and dedicated hosts (`www`, `lez`), free Universal SSL (Full strict, Always Use HTTPS), free Cache Rule and WAF rule, outbound-only Cloudflare Tunnel (`cloudflared`) to `serve.mjs` on a machine we run next to a local Storage node, **no Cloudflare Worker by design** (Workers bill per request; static/CDN/WAF/Tunnel carry zero marginal cost so floods cannot run up a Cloudflare bill), trust vs cost trade-off. | `src/notes/COST-RULES.md`; `src/notes/PLAN-SUBDOMAINS.md`; `src/notes/lns-gateway-subdomains.md`; `src/gateway/GATEWAY.md` |
| §9.2, §9.3 | `lns publish` notes: Storage has no rent/marketplace yet (§5.11), private-holder updates take minutes (§4.9), `lns.replace` `command` is optional when `output` already exists. | `src/gateway/single-publish.mjs:238`; `src/notes/logos-storage-node-m2.md`; `src/registry/SPEC.md` §8 |
| §10.2.3 | **Gateway Storage cap wording fixed:** changed "100 MiB for a Storage file" to "10 MiB inline or 25 MiB for a download on the gateway, with a 100 MiB ceiling in `storage.mjs`". | `src/gateway/serve.mjs:59-60`; `src/gateway/storage.mjs:12` |

## Privacy first and 0.4 plans (2026-11-27, second pass)

Sections renumbered: Privacy §2, Accessibility §3 (written separately), names §4 … reviews §11. Section numbers in this file follow the new order; `SPEC.md §…`, `REPORT §…`, `GATEWAY.md §…` and `STATIC-PROFILE.md §…` are those documents' own sections.

| Fact | Source |
|---|---|
| §2.2 Registry knows only the Argon2id identifier; no list of names; shared salt, dictionary once for all registries; ~70–140 ms, 64 MiB; ~50× PBKDF2 cost on GPU; 5M names < 1 h on one GPU | S `SPEC.md` §1, §3; S `core/src/lib.rs` (`name_seeds(id)`, instructions take `id: NameId`); G `derive.mjs` |
| §2.3 Owner tag `SHA-256("logos-names/v5/owner" ‖ id ‖ account)`; public holders findable by testing accounts; private holders via privacy-preserving transactions proven locally; clients never tie a name to an account | S `SPEC.md` §1, §8 ("Private holders"); S `core/src/lib.rs:509` `owner_tag` |
| §2.3 Names module registers to a public account in the open wallet | S `SPEC.md` §12.5 (`register_name(name, owner, private_account)`, owner is public, `CommitPublic`) |
| §2.4 Commitment `SHA-256("logos-names/v5/commitment" ‖ id ‖ tag ‖ secret)`, reveal recomputed with payer's tag, min ages and 24 h max | S `SPEC.md` §8; S `core/src/lib.rs:520` `commitment`, `:104` `MIN_COMMIT_AGE_MS`, `:116` `PUBLIC_MIN_COMMIT_AGE_MS`, `:118` `MAX_COMMIT_AGE_MS` |
| §2.4 Observer table (public vs private registration); expiry and fee public; deposit in the name's deposit account | S `SPEC.md` §1 ("When a name expires and what was paid"), §8 ("Private holders": chain sees effects on public accounts and the fee arriving, not the private account) |
| §2.5 Payments: private to `npk`/`vpk` preferred (SHOULD); recipient always hidden; sender/amount hidden only from a private account; public account shows balance and history; `send` prefers private keys; `receive_privately` removes the public account | S `SPEC.md` §1, §6 ("Paying a name"), §12.5 (`recipient`, `send`, `receive_privately`, `set_account`) |
| §2.8 Gateway known-names index: real names opened through it with derived `{id, key}`, max 100,000, no visitor data | G `flood.mjs:206-220` `KnownNamesIndex` (`maxEntries = 100_000`, map of name → `{id, key}`) |
| §2.11 Publishing reveals record update, CIDs/tree, uploader IP to the Storage node | Previous privacy page §9.6 (rows above); R §7 ("Publisher") |
| §2.12 Private-holder path not yet run on LEZ 0.4 | S `SPEC.md` §8 ("This path has not yet been run on LEZ 0.4") |
| §4.10 Planned subnames: one level `label.parent`; revocable or permanent per subname; permanent stay on parent transfer/release, revocable follow the parent; fee only; parent may sell at one price, payment to parent, sold = permanent, sales can be switched off; `--` banned in new names | Jef's decisions 2026-11-27, `~/.claude/projects/-Users-jef-logos/memory/lns-04-subnames-and-fees.md` |
| §4.10 Planned prices: charge instead of deposit; 30 days / 1 year / 5 years or permanent; tiers 5, 6–7, 8+; 1–4 stay admin-assigned; admin-adjustable table in US dollars, adjustable LEZ rate, oracle later | Jef's decisions 2026-11-27, `~/.claude/projects/-Users-jef-logos/memory/lns-04-subnames-and-fees.md` (placeholder prices deliberately not stated) |
| §8.2 Planned host form `blog--alice.nameswallet.app`, one-level wildcard; `lns://blog.alice` stays the address | Jef's decisions 2026-11-27, `~/.claude/projects/-Users-jef-logos/memory/lns-04-subnames-and-fees.md` |
| §8.5.3 `Strict-Transport-Security: max-age=31536000; includeSubDomains` (no preload) on every gateway response; same on apex `nameswallet.app`; live since 2026-11-27 | G `serve.mjs:474` `applySecurityHeaders`; `curl -sI https://nameswallet.app/` and `https://web.nameswallet.app/` on 2026-11-27 both return it |

## Contradictions found between sources

1. **SVG draw operations:** `STATIC-PROFILE.md` says "max 512 draw ops" per SVG; code has `MAX_SVG_OPS = 256` per SVG and 1,024 per page (B `rs/sanitize.rs:27`, `:31`; `logic.mjs:22`). Pages use the code value.
2. **Avatar size:** S `seal` caps every text value at 512 bytes and the `names` CLI runs `validate_profile` before sealing; the browser (`logic.mjs:620`, `cache.rs:622`) caps the base64 `data:` URL string at 12,288 bytes (~9 KiB raw); `lns publish` (`icon.mjs:289`) caps the **raw image file** at 12,288 bytes (so 9–12 KiB raw passes `lns publish` but fails the browser and sealed-record cap). Both discrepancies are documented in §4.6 and §9.6.
3. **Reserved labels:** R §3 item 5 and G8 say `update(s)`, `release(s)`, `storage`, `docs`, `blog`, `files`, `staging`, `beta` are still free; G `reserved.mjs` (edited 11:01, after the report) reserves them; total is 101 (`RESERVED_LABELS.size`). The old page's "41 more look-alike names" = 31 in round 3 + these 10.
4. **Old design docs:** B `README.md`, `DESIGN.md`, `AGENT.md` describe the loopback/WebKit line, `cid.type=manifest|single`, the `/_logos/rpc` chain door and the iframe sandbox. G `README.md` (top half) describes the older `/lns/<name>/` snapshot gateway. The live code is the native renderer and `serve.mjs`; pages follow the code.
5. **"Verified by its CID":** `STATIC-PROFILE.md` intro says files are verified "by their CID and SHA-256"; R X2 and `storage.rs:46` show the CID multihash is never checked. Pages say SHA-256 only.
6. **`cid://`:** `STATIC-PROFILE.md` lists `cid://` references as loadable, and `links.rs:264` / `logic.mjs:570` / `sanitize.rs:572` parse and preserve `cid://` URLs; however `Main.qml:1762` and `lib.rs:1810, 2199` refuse bare `cid://` navigation and `lib.rs:1283` `resolve_asset_target` never fetches a `cid://` subresource. The gateway (`serve.mjs:1342`) maps a `cid://` subresource only when that CID appears with a pinned SHA-256 in the site's root list, current folder list, or manifest.
7. **Gateway reserved list in GATEWAY.md** names `wallet`, `apps`, `explorer`, `lns`, `browser`, `basecamp` as reserved hosts; `reserved.mjs` does not reserve them (they are LNS-locked or held by the site owner, per its comment and M `lns-gateway-subdomains.md`).
8. **Two cap sets:** `sanitize.rs` (`MAX_INPUT` 128 KiB, depth 32) vs `static_render.rs` (512 KiB, depth 64). The native renderer path is `render_static_page` in `static_render.rs`; Appendix B uses its values.
9. **Font formats in Names Browser:** `static_render.rs:1928-1935` accepts `data:font/woff` and `woff2` prefixes in CSS, and the previous spec draft claimed the Names Browser accepts TTF, OTF, WOFF and WOFF2; however `cache.rs:178-187, 340-349, 1178-1183` (`sanitize_and_isolate_font`) rejects WOFF and WOFF2 and loads only raw TTF/OTF SFNT files. Fixed in §6.4, §7.7, §7.9, §7.10.2, B.4.
10. **Reserved shortlist count in older note vs compiled registry:** `src/notes/lns-next-registry-model.md` cites 24,027 reserved names (prior to deduplicating overlap with 1–4 char names); `src/registry/SPEC.md:464-465` and `src/registry/core-lib.rs:697` give the compiled count: 1,823,508 (1–4 char) + 21,718 reserved = 1,845,226 names in `SHORTLIST_ROOT`. Spec uses the compiled count.

## Not confirmed

- Rendering in the Names Browser itself: checked statically only; no Basecamp runtime run (finding B31).
- Which avatar limit the deployed `names-lez04` CLI enforces (`seal` and `cli` Rust sources are not in `src/registry/`, so whether `--avatar` is exempted from `validate_profile`'s 512-byte text-value check could not be confirmed from code in this folder).
- Whether the Names Browser scrolls to a `#fragment` after navigating; same-page `#x` links are dropped (`rs/sanitize.rs:563` `resolve_safe_link`), so the site links to `page/#x` forms.
- Live deployment configuration on the host (e.g., whether `GATEWAY_ADMIN_TOKEN_FILE` is set and whether the one-time Cloudflare purge G36 has been run) cannot be checked without live network/host access.

## §3 Accessibility (`site/accessibility/index.html`)

Rewritten 2026-11-28. **B** = Names Browser source, branch `release-0.4.7`, commit `25519c2` (0.4.9 / core 0.3.9; `basecamp/qml/` and `basecamp-module/rust-lib/src/`). **G** = gateway source as deployed 2026-11-28 (github.com/jefdiesel/lns-gateway, commit `00dbdcd`).

| Fact | Source |
|---|---|
| Tab path to links, summary toggles and controls; Enter/Space; scroll keys | B `StaticNode.qml:425`, `:603`, `:1073`; `StaticPage.qml:576-600`; `Main.qml:4326-4363`; headless Qt tests `test/qml-a11y/tst_items.qml` (6/6), `tst_a11y` (7/7) on Qt 6.9.2, 2026-11-28 |
| Two-tone focus ring drawn by the browser | B `StaticNode.qml:34-35`, `:628`; `logic.mjs:5576` `focusRingColor` |
| Roles and names from the render tree; aria-label names links, images, svg, details, tables, lists, regions; cell names include headers | B `StaticNode.qml:129` `qtAccessibleRole`; `logic.mjs:5795` `computeTableCellHeaders`, `:5970` `computeNodeAccessibleInfo`; JS tests "a11y 0.4.9: aria-label names …" |
| Page lang → locale + description; element lang kept where it differs, inherited, said in description | B `StaticPage.qml:553-556`; `static_render.rs:1139-1160` `element_lang`, `apply_effective_lang`; `logic.mjs:5959-5980`; Rust test `element_lang_is_kept_where_it_differs_from_the_page` |
| Qt 6.9 has no per-item language for accessibility | Qt 6.9.2 headers: `QQuickAccessibleAttached` properties are role, name, description, id, ignored and the state flags; `QAccessible::Attribute` is only Custom, Level |
| Select, Select all, copy plain text | B `StaticPage.qml:337` `selectAllText`, `:361` `copySelection`; `tst_select` (8/8) |
| Page text size 80–200% × Basecamp scale | B `Main.qml:168`, `:172`, `:4271`; `lib.rs:638`; `tst_textsize` (3/3) |
| Zoom 50–200%, per tab | B `Main.qml:1114` `setZoom`; `logic.mjs:3475` `clampZoomPercent` |
| prefers-contrast: more from theme, Qt 6.10+ system hint, or Settings > More contrast | B `Main.qml:149-162`; `static_render.rs:2239` `eval_media_feature`; `tst_motion` (3/3) |
| Reduce motion setting: prefers-reduced-motion: reduce, chrome animations (320 ms badge, 120 ms load bar) off; default off | B `Main.qml:155-162`, `:4249`, `:4843`, `:5076`, `:5694`; `lib.rs` `reduce_motion`; `tst_motion` (3/3); Rust test `a11y_reduce_motion_and_more_contrast_settings_persist` |
| Refused images keep alt; alt drawn at ≥ 48×24 | B `static_render.rs:4666`; `StaticNode.qml:1457-1475` |
| Caption kept and named; column widths from content | B `static_render.rs:5432`; `logic.mjs:5877` `computeTableColumnWidths`; `StaticNode.qml:1748`; JS test "table column widths follow the content" |
| Visually hidden text kept; same-page #id links | B `static_render.rs:4570` `hidden_mode`, `:4597` `clean_anchor_id` |
| Reading view, Ctrl+Shift+R | B `ReadingPage.qml`; `Main.qml:4345` |
| Real Basecamp: lns://web loads with the browser opened first and with Storage started first | M2 test Basecamp 0.3.2, 2026-11-28, with 0.4.9 / 0.3.9 installed; screenshots and logs kept with the release notes |
| Gateway attribute block list | G `sanitize.mjs:89-100` `isForbiddenAttr`, `:1705-1716` |
| Gateway keeps lang/dir, alt, title, role, aria-*, tabindex, caption, scope, headers, label; SVG keeps role, tabindex, title, desc, aria-* | G `test/a11y.test.mjs` "the sanitiser keeps …"; `sanitize.mjs:1750`, `:1801`, `:876-909`, `:1152` |
| No-such-page page: `lang="en"`, `main` | G `sanitize.mjs:1818`, `:1827` |
| Banner: role="region" aria-label="LNS gateway", underlined links, focus ring via custom property + first layer, clamp(12px, 0.75rem, 32px), invisible-copy spacer | G `sanitize.mjs:1243`, `:1262`, `:1266-1277`, `:1306`, `:1311-1353`; `test/a11y.test.mjs` |
| Banner measurements (ring 3px #fde68a on first Tab, incl. a page with `*{outline:0!important}`; 71 px banner = 71 px spacer at 390 px; 12 px with `html{font-size:1px}`; 18 px with a 24 px default) | Headless Chrome over the DevTools protocol, web.lnsweb.online and local test pages, 2026-11-28 |
| Sanitizer revision `s4` changes ETags so caches revalidate to the new banner | G `sanitize.mjs:323`, `serve.mjs:1477-1479` |
| Banner contrast 15.3:1, 10.1:1, 9.6:1 | WCAG relative-luminance formula on the colours above |
| `lns publish` accessibility checks (§3.4.1 box, §3.5 items 6 and 8, §3.6) | G `a11y-check.mjs`, `single-publish.mjs` step 1, `test/a11y-check.test.mjs`; this spec's 12 pages: 0 errors, 0 warnings on publish, 2026-11-28 |
| Not confirmed | Any screen reader (VoiceOver, Orca); a keyboard-only or low-vision pass by a person; the banner in browsers other than Chrome |

## Gateway move to lnsweb.online (2026-11-27)

| Page / section | Fact | Source |
|---|---|---|
| all pages, §8.2, §8.5.2, §8.10 | Sites served at `<name>.lnsweb.online`; `lnsweb.online` is a separate registrable domain used only by the gateway; apex redirects to `web.lnsweb.online` | Deployment change made 2026-11-27 (Jef); LIVE: `curl -sI https://lnsweb.online/` on 2026-11-27 redirects to `https://web.lnsweb.online/` with HSTS |
| §8.10 | Old `<name>.nameswallet.app` redirect permanently (301, path and query kept) to `<name>.lnsweb.online`; `lez.nameswallet.app` and `www.nameswallet.app` not redirected | Deployment change made 2026-11-27; Cloudflare zone settings (nameswallet.app). Not yet seen live at the time of writing |
| §8.10, §8.5.3 | New zone: proxied wildcard DNS to the same Tunnel and gateway process, same firewall rule (GET/HEAD only, one label, no Punycode, scanner paths, host length limit 46), same cache rule, HSTS `max-age=31536000; includeSubDomains` (no preload), Always Use HTTPS, TLS Full (strict) | Cloudflare zone settings (lnsweb.online), 2026-11-27; LIVE: `curl -sI https://web.lnsweb.online/` on 2026-11-27 shows `server: cloudflare`, HSTS and the gateway CSP (answered 404 before the domain switch) |
| §8.2, §8.10 | `GATEWAY_DOMAIN=lnsweb.online` (code default in `gateway-config.mjs:7` is still `nameswallet.app`) | Gateway LaunchAgent `GATEWAY_DOMAIN`, switched 2026-11-27; G `gateway-config.mjs:7` |
| §8.11, §10.5.3, §11 | User sites no longer share a registrable domain with the wallet site; PSL request for `lnsweb.online` planned, not submitted; risk between user sites remains (G7 reduced, not closed) | Deployment change made 2026-11-27 (Jef); R G7 |
| §4.10, §8.2 | Planned subname host form `blog--alice.lnsweb.online` | Deployment change made 2026-11-27 (Jef); replaces `blog--alice.nameswallet.app` in the row above |
| §8.8 | Abuse page stays at `nameswallet.app/abuse`; browser download at `nameswallet.app/browser`; RPC `lez.nameswallet.app` | Deployment change made 2026-11-27 (unchanged hosts) |
| footer, every page | "also served at web.lnsweb.online" | `tools-meta.py` `BASE = "https://web.lnsweb.online/"` |

## Planned name economics (2026-11-27)

| Page / section | Fact | Source |
|---|---|---|
| §4.10.1 (`site/names/index.html`) | LNS names charged instead of deposit: 30-day, 1-year and 5-year terms (renewable by anyone while live or in grace) plus one-time permanent purchase; length tiers 5, 6–7, 8+ characters (1–4 stay locked and admin-assigned); admin-adjustable LEZ price table (no dollar prices, no exchange-rate oracle; changes apply to new purchases and renewals only); payments go to an admin-controlled treasury. Replaces the withdrawn USD-table note in the earlier §4.10 row (placeholder prices deliberately not stated). | Design decisions 2026-11-27 (`notes/lns-04-subnames-and-fees.md`, `notes/LNS-NAME-ECONOMICS.md` §2, §6) |
| §4.10.2 (`site/names/index.html`) | What keeps an LNS name live (table): term names live while paid + 30-day grace, then ~21-day falling re-release premium (admin sets starting premium; premium goes to treasury) before opening at normal price with old records and page gone; permanent names live until released; revocable subnames live while parent is live and unrevoked (follow parent on transfer, end on parent lapse/release); permanent subnames live until released by their own holder. | Design decisions 2026-11-27 (`notes/LNS-NAME-ECONOMICS.md` §3, §6; `notes/lns-04-subnames-and-fees.md`) |
| §4.10.3 (`site/names/index.html`) | Resale: LNS names are transferable; each LNS name has a tied 1-of-1 NFT in the 0.4 registry and moving one moves the other; atomic on-chain sales through the name-NFT sell/buy path pay 97.5% to the seller's payment account and a fixed 2.5% fee to the treasury while transferring the name in the same transaction (clearing old records, page and receiving keys); plain transfers and gifts stay free (off-chain sales avoiding the fee accepted); no marketplace, custody or dispute service — Names Wallet and `nameswallet.app` only show listings and run on-chain buys. | Design decisions 2026-11-27 (`notes/LNS-NAME-ECONOMICS.md` §4–§6; `notes/lns-04-subnames-and-fees.md`) |
| §4.10.4 (`site/names/index.html`) | Subnames (tidied): one level (`label.parent`); revocable or permanent per subname (shown on record); permanent stay on parent transfer/release, revocable follow parent; transaction fee only; parent sales at one set price (payment to parent in same transaction, sold subnames always permanent, sales can be switched off); gateway form `blog--alice.lnsweb.online`, real address `lns://blog.alice`; `--` banned in new LNS names. | Design decisions 2026-11-27 (`notes/lns-04-subnames-and-fees.md`) |
| §4.10 (`site/names/index.html`) | Open items before deployment: permanent price multiple (20–25× yearly proposed) and keeping ownership private for private holders on the tied NFT side. | Design decisions 2026-11-27 (`notes/LNS-NAME-ECONOMICS.md` §6; `notes/lns-04-subnames-and-fees.md`) |


## Raw route, video/audio and planned gated sites (2026-11-28)

Read on 2026-11-28. Where a Neon draft and the code disagreed, the code won (list at the end).

Path keys for this section:

- **GW** = `~/logos/lns-gateway` at `430449a` (on `origin/main`). The live gateway on the M2 runs this commit: its `serve.mjs` and `sanitize.mjs` SHA-256 match `430449a` exactly (`8d741c3c…`, `3d6ccd9d…`). HEAD `3b61953` (subnames) is not deployed and changes nothing cited here.
- **AN** = `jefdiesel/logos-node-android` branch `wallet-04-fix` at `efa7619`; `AN/k/` = `android/app/src/main/java/io/github/jefdiesel/logosnode/`. Video merged from `browser-video` in `d015115` (0.5.36); raw route in `61c3afb` (0.5.34). No release tag contains either; the latest release is `android-v0.5.32` (pre-release).
- **NB10** = `~/logos/lns-browser-047/lns-browser` branch `video-0.4.10` at `27a11fb` (Names Browser 0.4.10 / core 0.3.10, local, not pushed, not released). `NB10/rs/` = `basecamp-module/rust-lib/src/`. **NB9** = `~/logos/neon-browser-gate/lns-browser` at `fe39a8f` (0.4.9 base).
- **GATE** = `~/logos/neon-gate-impl/notes/LNS-GATE-DESIGN.md` and `BROWSER-UNLOCK.md` (design only, 2026-11-28); **GATEJS** = `~/logos/neon-gate-impl/publisher/gate.mjs` at `85c3245` ("not compiled" draft; formats checked against GATE).
- **LIVE** = `curl` against `https://web.lnsweb.online/` on 2026-11-28.

| Page / section | Fact | Source |
|---|---|---|
| §1 status, builds | Gateway raw route and Range/media live | GW (deployed hash match above) |
| §1 builds, §6.2.4, §7, §10 | Android browser: branch `wallet-04-fix`, raw route from 0.5.34, video/audio from 0.5.36, not released (latest 0.5.32 test build) | AN `git log` (`61c3afb`, `d015115`), `git tag --contains 61c3afb` (none), `gh release list` |
| §1 builds, §7.11, §7.11.1, B.3 | Names Browser 0.4.10 in progress: card, Play downloads whole file, checks SHA-256, opens checked copy with the default player; captions as a text panel | NB10 commit `dc3970d` message; NB10 `STATIC-PROFILE.md`; NB10/rs `media.rs:379` (`/usr/bin/open`), `:394` (`xdg-open`) |
| §1.4 | Desktop Names Browser does not use the raw route (clause removed) | `grep -r lns/raw` over NB10 `basecamp*`: no match |
| §4.4, §5.12, §6.12, §9.13, §10.2.7, §12, B.5 | Gate keys, tree files, formats (`LNSR1` 78 B header + 1,168 B entries, 3,500 per shard, `LNSG1`, domains `lns-gate/v1/*`), moves, wallet calls, box office, privacy, threats; all planned | GATE §1–§5; BROWSER-UNLOCK §1–§7; GATEJS `RING_HEADER_LEN`, `MAX_RING_ENTRIES_PER_SHARD`, `DOMAIN_*` constants, `gate.paths` validation |
| §5.12.3 | `lns.json` gate schema not frozen | GATEJS is an uncompiled draft; no shipped `lns publish` reads gate config |
| §6.2.4 | Android order: own Storage node (`/network/stream`, then `/data/<cid>`), then raw route unless `gateway=off`, else refused; gateway bytes checked like Storage bytes; sanitized pages never fetched | AN `BROWSER.md` "Byte sources"; AN/k `LnsVerifier.kt:187` `GatewayByteSource`, `fetchVerified` (`fallback = if (gatewayOff) null`), `:996` `fetchAndVerifyFromSources` |
| §6.3, §7.11 rule 4, §7.11.1, §10.2.6 | Checked media copies: Android `cache/lns-media`, deleted on leaving the page or closing the browser, budget `max(2 × cap, 100 MB)`; 0.4.10 deletes on exit, next start or after 24 h, folder 0700 / files 0600 | AN `BROWSER.md` "Video and audio"; AN/k `BrowserActivity.kt:160`, `:1134`; NB10/rs `media.rs:21` `MEDIA_TMP_MAX_AGE`, `:62`, `:257`; NB10 `dc3970d` message |
| §6.10, §8.5.4 | Raw route: current tree only, same no-site 404, 502 `no-store` on mismatch or incomplete tree, headers, immutable cache, takedown 451, purge of served raw URLs | GW `serve.mjs:1925–2004` (handler), `:1495` `buildRawIndex`, `:1563` `rememberRawServed`, `:87` `RAW_HTTP_CSP`; GW `GATEWAY.md` §8; GW `test/raw-route.test.mjs`; LIVE (bogus CID → 404, `max-age=300`) |
| §8.5.4 | `HEAD` fetches and checks the whole blob before answering | GW `serve.mjs` raw handler: `fetchVerifiedBlob` runs before the method is looked at; `sendBytesWithRanges` ends without a body on `HEAD` |
| §8.3, §8.5.3, §8.5.5 | Single range → 206 from the checked copy; bad range → 416 `no-store` with `bytes */size`; several ranges, other units, stale or weak `If-Range` → 200; sanitized HTML/CSS/SVG not ranged at the origin | GW `serve.mjs:170` `parseByteRange`, `:195` `sendBytesWithRanges`, `:1750` (only non-sanitized kinds call it); GW `test/media-range.test.mjs`; GW `GATEWAY.md` "Media and byte ranges" |
| §8.5.3, §8.5.5 | The CDN can still answer ranges on cached sanitized files | LIVE: `curl -r 0-99 https://web.lnsweb.online/` → `206`, `content-range: bytes 0-99/25899` (and `og.png` → 206) |
| §8.5.1, §8.9, B.3 | `.vtt` = `text/vtt; charset=utf-8` with `ACAO: *`; media (`.mp4 .webm .mp3 .ogg .wav`) capped at the download cap, 25 MiB | GW `serve.mjs:97–152` `SERVED_TYPES`, `CORS_ASSET_EXTENSIONS`, `MEDIA_EXTENSIONS`, `:161` `maxBytesForSitePath`; GW `GATEWAY.md` `GATEWAY_MAX_DOWNLOAD` row |
| §8.5.6, §12.6 | Gateway notice under `gate.paths` planned; raw route unchanged | GATE §2.5 "HTTPS gateway"; nothing in GW handles `gate` |
| §8.8 | Raw route purge rule | GW `GATEWAY.md` §8 "Takedowns and the edge cache"; the live LaunchAgent sets no `GATEWAY_CF_ZONE`, so the whole-zone purge applies |
| §7.10.1 | Gateway keeps `autoplay`/`preload` and `<track>` | Ran GW `sanitize.mjs` `sanitizeHtml` on `<video autoplay muted preload="auto"><track …>`: output keeps all three |
| §7.2, §7.2.2 | Released browsers still remove `audio video source track` with content | NB9/rs `static_render.rs:66` `STRIP_CONTENT_TAGS` (20 tags incl. the four); NB10/rs `static_render.rs:71` drops them (16 tags) |
| §7.11 rules 1–3, §7.11.1 (Android) | Same-site only, refused forms, extension list, rebuilt tag `controls preload="none" controlslist="nodownload"` + `playsinline` (video), kept attributes, `<track>` dropped, stray tags → space, 50 MB default / 10–200 / Off, metered ask > 10 MB or unknown, 16 per page, size hint from `datasetSize` or raw `HEAD` | AN/k `LnsMedia.kt:13–60` (rules, `MEDIA_MIME`, `DEFAULT_CAP_MB`, `CAP_CHOICES_MB`, `ASK_ON_METERED_OVER_BYTES`, `MAX_MEDIA_PER_PAGE`), `:100` `STRAY_RE`, `:209–235` `render`; `LnsVerifier.kt` `probeSize` (Storage `network/manifest`, raw `HEAD`); `BrowserActivity.kt:958`, `:1148` |
| §7.11 rule 6, §8.9 | Android message for a file too big for the gateway | AN/k `LnsMedia.kt:250` and `BrowserActivity.kt` ("the public gateway doesn't serve files this big. Your own Storage node can") |
| §7.11.1, §7.9 (0.4.10) | 50 MiB default, 1–500 MiB; 32 media per page; WebVTT ≤ 512 KiB; kept attributes; `loop`/`muted` ignored; first same-site `source`, 8 sources / 8 tracks | NB10/rs `lib.rs:271–273` (MiB: `* 1024 * 1024` at `:1132`), `static_render.rs:50` `MAX_PAGE_MEDIA`, `cache.rs:721` `MAX_VTT_BYTES`; NB10 `STATIC-PROFILE.md` media rows |
| §7.9 (0.4.10) | Over-cap file gives a plain "exceeds the configured limit" message | NB10/rs `lib.rs:3923`, `:4170`, `:4195` |
| §10.2.6 | Android status line and refusal are native views; strings "Checking the video before it plays… 40%" and "Video refused: it doesn't match the hash in the site's record." | AN/k `BrowserActivity.kt:1077`, `:1093`, `:1108–1122` (`showMediaStatus`, a native `TextView`, `:1214`) |
| §10.2.6 | Metered question is a native dialog | AN/k `BrowserActivity.kt:1153–1176` |
| §10.2.6 decoder and tracking rows, §7.11 rule 5 | Android plays through the WebView's own player, no media library; browser in its own `:browser` process apart from the wallet; outside URLs refused in markup and by `shouldInterceptRequest`; random per-view player token | AN `BROWSER.md` "Video and audio" ("The phone's own decoders", "No other way in") and "WebView lock-down"; AN/k `LnsMedia.kt:13–28` |
| §8.6 | `/.lns/raw/<cid>` cached `public, max-age=31536000, immutable`; 416 `no-store` | GW `serve.mjs:73` `CACHE_CONTROL_IMMUTABLE`, `:77` `CACHE_CONTROL_NO_STORE`, raw handler and `sendBytesWithRanges` |
| §8.5.4, LIVE | New root's raw URL: `HEAD /.lns/raw/zDvZRwzm769i…` → 200, `application/octet-stream`, `immutable`, `x-lns-sha256: c5550d95…` | LIVE, after the publish of 2026-11-28 (block 84907) |
| §10.1, §10.3.1, §10.6 | Restatements of §6.2.4, §7.11 and §12 (media threats, raw route as a byte source, claim wording) | Same rows as §6.2.4, §7.11, §10.2.6 and GATE §3 above |
| §7.11 status, §7.2.2, §10.2.6 | 0.4.6 is the build offered for download; 0.4.7 to 0.4.9 are not on the download page | `curl -sL https://nameswallet.app/browser`: mentions 0.4.6 only (2026-11-28) |

### Changes made to the Neon draft after checking the code (2026-11-28)

1. Branch `browser-video` → `wallet-04-fix`, and "not yet released" added everywhere (AN tags).
2. "The desktop Names Browser opens the verified file in the computer's own player" was written as current; it is 0.4.10, in progress. Marked so on every page.
3. §7.2 and §7.2.2: the draft allowed `video audio source track` and took them off the removed list. Released builds still remove them (NB9), so the list is restored and 0.4.10's change is noted.
4. §7.2.1: the draft's attribute lists were wrong for both clients (Android adds `playsinline` itself and drops `<track>`; 0.4.10 ignores `loop`/`muted` and shows captions). Replaced by the per-client table §7.11.1.
5. "Names clients do not yet draw captions": false for 0.4.10 (captions panel). Removed.
6. §1.4: the raw-route clause sat on the desktop Names Browser bullet; desktop does not use the raw route. Removed.
7. "Sanitized files are never ranged": true at the origin only; the CDN answers 206 on `/` (LIVE). Scoped.
8. Quoted UI strings corrected to the real Android text.
9. "Released Names Browsers (0.4.6 to 0.4.9)": only 0.4.6 is offered for download, so "released" was dropped; the "WebView renderer sandbox" clause had no source and was cut.
10. §12: present-tense Android unlock reworded as planned; proof time marked as an estimate not yet run on 0.4; renewal-reopens listed as a decision still to confirm (GATE §5 decision 2); "unlinkable" and ML-KEM ciphertext privacy hedged as in GATE §3; "browser's 4 MiB asset cap" (no such general cap in the spec) → "a ring file under 4 MiB".
11. Citations of private, unpublished notes (`RAW-ROUTE-SPEC.md` is git-excluded in GW, `VIDEO-SPEC.md` untracked, the GATE notes) replaced on the pages by code, `GATEWAY.md` and tests.
12. Prose em dashes in the new text replaced (the base pages use none in prose).

### Not confirmed (2026-11-28)

- The Android raw-route and video builds are not in a published release, so outside users cannot run them yet.
- Names Browser 0.4.10 is local only (not pushed, not released).
- Every gate fact is design: `lez_nft` v3 is not deployed on the v0.4 testnet, the private path has not been run on 0.4, and GATEJS is not compiled.

## Private route and direct fallback (2026-11-28, §2.7)

Path key **B11** = `~/logos/lns-browser-047/lns-browser`, branch `fetch-honest-0.4.11` (Names Browser 0.4.11 / core 0.3.11). **A** = `jefdiesel/logos-node-android` branch `wallet-04-fix` at `5e9ec16`. **SM** = `logos-co/logos-storage-module` at `7548f41` (the commit in Basecamp 0.3.2's build list), `src/storage_module_plugin.cpp`.

| Fact | Source |
|---|---|
| Private probe = asynchronous `downloadManifest(cid, isPrivate=true, advertise=false)`, answered by `storageDownloadManifestDone` | B11 `qml/Main.qml` `runPrivateProbe`; B11 `rs/lib.rs` `storage_download_manifest`; SM `downloadManifest` (async, `FetchManifestCtx`) |
| `isPrivate=true` tunnels over Mix; a private download asks no connected peer | SM method doc strings ("if true, tunnels the download over Mix"); Storage PR #1602 description (connected peers are never asked on the Mix path) and its closing comment |
| 8 s probe, 2 min memory, one direct retry after a failed private download | B11 `qml/logic.mjs` `MIX_PROBE_TIMEOUT_MS`, `MIX_DOWN_REMEMBER_MS`; `Main.qml` `fallBackToDirect` |
| Sticky per page, reset on navigation; badge "✓ DIRECT" / "✓ VERIFIED · DIRECT"; accessible name "Verified, fetched directly"; inspector sentences | B11 `logic.mjs` `mergeFetchRoute`, `beginTabNavigationState` (`fetchRoute: ""`), `formatBadgeState`, `formatBadgeAccessibleInfo`, `formatFetchRouteDetails`; `logic.test.mjs` "0.4.11 fetch route" |
| Only fetch privately (Mix), off by default; core refuses direct calls and the HTTP backend | B11 `rs/lib.rs` `private_only`, `PRIVATE_ROUTE_UNAVAILABLE`, test `fetch_route_direct_fallback_and_only_fetch_privately_setting` |
| Inspector text colours | B11 `Main.qml` (`root.ink` = `Theme.palette.text`, `root.card` = `Theme.palette.backgroundSecondary`); design system LightTheme `#1B1A17` on `#F1EDE4` |
| Private downloads hung ~28 s and failed with Basecamp's stock library (0.4.6 to 0.4.10) | M2 log 2026-11-28 12:52 (`~/logos/reviews/evidence-2026-11-28-lns-browser-0410/m2-049-comparison.log`: "All Mix lookup proxies failed", "Failed to INIT … Failed to fetch manifest") |
| Mix relays unreachable | Storage issue #1603 (filed 2026-11-27) |
| #1602 closed by design, quote | Logos maintainer comment on PR #1602, 2026-11-28 |
| Android labels, delivered-bytes-only rule | A `LnsFetchPath.kt`, `BrowserActivity.kt` `showVerificationDetails`; CI run 46179241374 |
| Real check on the M2 test Basecamp: stock 5e8b39ab, direct lookup ~170 s and stalled downloads, lns://web not loaded; d662cbbb (v0.5.3 + bac50f6: lookup fix, connected-peer manifest ask only when `transport == Direct` in `manifest/protocol.nim`, bounded want-have in `blockexchange/engine/engine.nim`), lns://web loaded in ~2 min with ✓ DIRECT, the private probe never answered although the connected seed held the files | `~/logos/reviews/evidence-2026-11-28-lns-browser-0411/` (logs and screenshots); `~/Downloads/basecamp-apps/INSTALL-0.4.11.md` |
| Direct manifest wait up to 4 min | B11 `logic.mjs` `DIRECT_MANIFEST_TIMEOUT_MS`; `Main.qml` `fetchDirectManifest` |
