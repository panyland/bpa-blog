"""Strip unfinished posts from the site before it is deployed (run by .github/workflows/static.yml).
A post is live when its card in index.html has the class "julkaistu":  <div class="blogikirjoitus part-1 julkaistu">
Every other card is replaced by a "coming soon" title in its part (<ul class="osa-tulossa">, no link),
an empty card grid is dropped, and the post's posts/<slug>/ folder is deleted from the deployed copy.
Locally nothing changes, so all upcoming posts stay visible as cards when you open index.html.
Run from the repo root: python3 tools/publish_filter.py  (CI only: it edits files in place)."""
import re, shutil

CARD = re.compile(r'\n[ \t]*<div class="blogikirjoitus ([^"]*)">.*?</a>\s*</div>[ \t]*\n', re.S)
SECTION = re.compile(r'(<section class="osa[^"]*" id="[^"]+">)(.*?)(\n[ \t]*</section>)', re.S)

idx = open('index.html', encoding='utf-8').read()
live, hidden = [], []


def filter_section(m):
    upcoming = []

    def keep(c):
        slug = re.search(r'href="posts/([^/]+)/', c.group(0)).group(1)
        if 'julkaistu' in c.group(1).split():
            live.append(slug)
            return c.group(0)
        hidden.append(slug)
        upcoming.append(re.search(r'<h3>(.*?)</h3>', c.group(0)).group(1))
        return '\n'

    body = CARD.sub(keep, m.group(2))
    if 'class="blogikirjoitus ' not in body:
        body = re.sub(r'\n[ \t]*<div class="blogikirjoitukset">\s*</div>', '', body)
    if upcoming:
        body += ('\n      <ul class="osa-tulossa">\n'
                 + ''.join(f'        <li>{t}</li>\n' for t in upcoming) + '      </ul>')
    return m.group(1) + body + m.group(3)


idx = SECTION.sub(filter_section, idx)
open('index.html', 'w', encoding='utf-8').write(idx)
for slug in hidden:
    shutil.rmtree(f'posts/{slug}', ignore_errors=True)

# Previous / next links (tools/prevnext.py) that point to a hidden post become an unlinked "Coming soon" box
NAVLINK = re.compile(r'<a class="sarjanav-linkki ([^"]*)" href="\.\./([^/]+)/index.html">(.*?)</a>', re.S)
for slug in live + [re.search(r'<a class="aloitus" href="posts/([^/]+)/', idx).group(1)]:
    path = f'posts/{slug}/index.html'
    html = open(path, encoding='utf-8').read()
    html = NAVLINK.sub(lambda m: m.group(0) if m.group(2) not in hidden else
                       f'<div class="sarjanav-linkki {m.group(1)} tulossa">'
                       + re.sub(r'\s*<img [^>]*>', '', m.group(3)) + '</div>', html)  # its thumbnail is deleted too
    open(path, 'w', encoding='utf-8').write(html)
print(f'live ({len(live)}): {", ".join(live)}')
print(f'hidden: {len(hidden)} posts')
