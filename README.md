# LNS web

The specification of **LNS web**: how an LNS name points to a website on Logos, and how every file is stored, checked and shown. Privacy first; accessibility as a core goal.

- **Read it:** [web.lnsweb.online](https://web.lnsweb.online/) in any browser, or `lns://web` in the Names Browser (Logos Basecamp).
- **Status:** draft, 27 November 2026. Describes Names Browser 0.4.6 (core 0.3.6; section 3 describes 0.4.9 / core 0.3.9), the gateway at `<name>.lnsweb.online`, and `lns publish`, on the LEZ 0.4 test line.

## What's here

| Path | What it is |
|---|---|
| `site/` | The spec itself: plain HTML and CSS, no scripts, written for the LNS Static Profile so it renders in the Names Browser and in ordinary browsers. One folder per section. |
| `SOURCES.md` | Where each number, limit and rule in the spec comes from. |
| `examples/` | Scripts that build the worked example in Appendix C. |
| `og-src/` | The share card (`card.html`, rendered to `site/og.png`). |
| `tools-sidebar.py` | Builds the left menu and the mobile menu from each page's headings. |
| `tools-meta.py` | Adds keywords, share-card and canonical tags, and the skip link. |
| `lns.json` | Publishes `site/` to `lns://web` with `lns publish`. |

## Publishing

```sh
python3 tools-sidebar.py && python3 tools-meta.py
git clone https://github.com/jefdiesel/lns-gateway                # Node 24+, no npm install
node lns-gateway/lns.mjs publish --lns-only --dry-run --strict     # check
node lns-gateway/lns.mjs publish --lns-only                        # sign with your names CLI
```

## Feedback

Open an issue for anything wrong, missing or unclear. Where the spec and the code disagree, the code is what runs: please report the difference.

## Licence

The specification text and images are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0). The scripts are dual-licensed under MIT or Apache-2.0, at your option.
