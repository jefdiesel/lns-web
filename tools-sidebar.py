#!/usr/bin/env python3
"""Generate the left menu on every page of the LNS web spec from the pages' own h2 headings.
Idempotent: replaces the top-bar <nav class="nav">…</nav> or a previous <!--side-->…<!--/side--> block,
and wraps <main> in <div class="layout">. Run after any content edit."""
import os, re, html
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
PAGES = [("", "Overview", ""), ("privacy/", "Privacy", "2."), ("accessibility/", "Accessibility", "3."),
         ("names/", "Names and records", "4."), ("format/", "Site format", "5."),
         ("verification/", "Verification", "6."), ("profile/", "Content profile", "7."),
         ("gateway/", "Gateways", "8."), ("publishing/", "Publishing", "9."),
         ("security/", "Security", "10."), ("reviews/", "Reviews", "11."),
         ("gated/", "Gated sites", "12."),
         ("appendix/", "Appendices", "")]
def heads(path):
    s = open(path).read()
    out = []
    for m in re.finditer(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', s, re.S):
        t = re.sub(r"<[^>]+>", "", m.group(2)); t = re.sub(r"\s+", " ", html.unescape(t)).strip()
        out.append((m.group(1), t))
    return out
for slug, title, num in PAGES:
    path = os.path.join(SITE, slug, "index.html")
    if not os.path.exists(path):  # a page still being written: linked in the menu, not rewritten
        print("skipped missing", slug); continue
    s = open(path).read()
    up = "../" if slug else ""
    items = []
    for oslug, otitle, onum in PAGES:
        href = (up + oslug) if oslug else (up or "./")
        cur = oslug == slug
        label = (onum + " " if onum else "") + otitle
        items.append(f'<a class="s1{" here" if cur else ""}" href="{href}">{html.escape(label)}</a>')
        if cur:
            for hid, ht in heads(path):
                if hid == "contents": continue
                items.append(f'<a class="s2" href="#{hid}">{html.escape(ht)}</a>')
    cur_label = next(((onum + " " if onum else "") + otitle for oslug, otitle, onum in PAGES if oslug == slug), "Overview")
    mitems = [i.replace('class="s1', 'class="m1').replace('class="s2', 'class="m2') for i in items]
    side = ('<!--side--><nav class="side" aria-label="Sections">\n' + "\n".join(items) + "\n</nav>\n"
            + '<details class="mnav"><summary><span class="burger">&#9776;</span> Sections <span class="mcur">' + html.escape(cur_label) + '</span></summary>\n'
            + '<nav aria-label="Sections (mobile)">\n' + "\n".join(mitems) + "\n</nav></details><!--/side-->")
    s = re.sub(r'<nav class="nav">.*?</nav>\n?', "", s, count=1, flags=re.S)
    if "<!--side-->" in s:
        s = re.sub(r"<!--side-->.*?<!--/side-->", side, s, count=1, flags=re.S)
    else:
        s = s.replace('<main class="doc">', '<div class="layout">\n' + side + '\n<main class="doc">', 1)
        s = s.replace("</main>", "</main>\n</div>", 1)
    open(path, "w").write(s)
print("sidebar written on", len(PAGES), "pages")
