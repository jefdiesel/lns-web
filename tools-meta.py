#!/usr/bin/env python3
"""Add share/SEO meta and a skip link to every page of the LNS web spec. Idempotent: replaces the
<!--meta-->…<!--/meta--> block and the <!--skip--> link. Run after content edits (and tools-sidebar.py)."""
import os, re, html, glob
ROOT = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(ROOT, "site")
BASE = "https://web.lnsweb.online/"
KEYWORDS = "LNS, LNS names, lns://, Logos, Logos Execution Zone, LEZ, Logos Storage, Names Browser, decentralized web, private names, content addressing, SHA-256, web accessibility, WCAG, specification"
for path in sorted(glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True)):
    rel = os.path.relpath(os.path.dirname(path), SITE); rel = "" if rel == "." else rel + "/"
    s = open(path).read()
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = html.unescape(m.group(1)) if m else "The LNS web specification: how an LNS name points to a website, and how every file is stored, checked and shown."
    e = lambda x: html.escape(x, quote=True)
    url = BASE + rel
    block = "\n".join([
        "<!--meta-->",
        f'<meta name="keywords" content="{e(KEYWORDS)}">',
        '<meta name="color-scheme" content="light dark">',
        f'<link rel="canonical" href="{url}">',
        '<meta property="og:type" content="article">',
        '<meta property="og:site_name" content="LNS web">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{BASE}og.png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="LNS web: The lns:// protocol. How an LNS name points to a website, and how every file is stored, checked and shown. Private names, accessibility, hash-checked files, no page code.">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{BASE}og.png">',
        "<!--/meta-->"])
    s = re.sub(r"\n?<!--meta-->.*?<!--/meta-->", "", s, flags=re.S)
    s = s.replace("</head>", block + "\n</head>", 1)
    s = re.sub(r'<!--skip-->.*?<!--/skip-->\n?', "", s, flags=re.S)
    s = s.replace("<body>", '<body>\n<!--skip--><a class="skip" href="#main">Skip to content</a><!--/skip-->', 1)
    s = s.replace('<main class="doc">', '<main class="doc" id="main">', 1)
    open(path, "w").write(s)
    print("meta:", rel or "/")
