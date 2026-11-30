"""Strip unfinished posts from the site before it is deployed (run by .github/workflows/static.yml).
A post is live when its card in index.html has the class "julkaistu":  <div class="blogikirjoitus part-1 julkaistu">
Every other card is removed from index.html and its posts/<slug>/ folder is deleted from the deployed copy.
Locally nothing changes, so all upcoming posts stay visible when you open index.html.
Run from the repo root: python3 tools/publish_filter.py  (CI only: it edits files in place)."""
import re, shutil

CARD = re.compile(r'\n[ \t]*<div class="blogikirjoitus ([^"]*)">.*?</a>\s*</div>[ \t]*\n', re.S)

idx = open('index.html', encoding='utf-8').read()
live, hidden = [], []


def keep(m):
    slug = re.search(r'href="posts/([^/]+)/', m.group(0)).group(1)
    if 'julkaistu' in m.group(1).split():
        live.append(slug)
        return m.group(0)
    hidden.append(slug)
    return '\n'


idx = CARD.sub(keep, idx)
open('index.html', 'w', encoding='utf-8').write(idx)
for slug in hidden:
    shutil.rmtree(f'posts/{slug}', ignore_errors=True)
print(f'live ({len(live)}): {", ".join(live)}')
print(f'hidden: {len(hidden)} posts')
