"""Add "previous / next post" links to the bottom of every post, in series order.
The order is read from index.html: the Introduction banner first, then the cards in the order they appear.
The links go between the <!-- Sarjanavigointi --> markers right after the post text; rerunning replaces them,
so run this again whenever posts are added, renamed or reordered.
On deploy, tools/publish_filter.py turns a link to an unpublished post into a muted "Coming soon" box.
Run from the repo root: python3 tools/prevnext.py"""
import re

idx = open('index.html', encoding='utf-8').read()

intro = re.search(r'<a class="aloitus" href="posts/([^/]+)/index.html">.*?'
                  r'<span class="aloitus-otsikko">(.*?)</span>', idx, re.S)
posts = [(intro.group(1), intro.group(2), None, None)]
for m in re.finditer(r'<div class="blogikirjoitus (part-\d)[^"]*">.*?href="posts/([^/]+)/.*?'
                     r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', idx, re.S):
    posts.append((m.group(2), m.group(3), m.group(1), m.group(4)))

START, END = '<!-- Sarjanavigointi -->', '<!-- /Sarjanavigointi -->'


def link(post, cls, direction):
    slug, title, part, label = post
    part_cls = f' {part}' if part else ''
    meta = f'\n        <span class="sarjanav-osa">{label}</span>' if label else ''
    return (f'    <a class="sarjanav-linkki {cls}{part_cls}" href="../{slug}/index.html">\n'
            f'      <img class="sarjanav-kuva" src="../{slug}/thumb.svg" alt="">\n'
            f'      <span class="sarjanav-teksti">\n'
            f'        <span class="sarjanav-suunta">{direction}</span>\n'
            f'        <span class="sarjanav-otsikko">{title}</span>{meta}\n'
            f'      </span>\n'
            f'    </a>\n')


for i, (slug, *_) in enumerate(posts):
    prev = link(posts[i - 1], 'edellinen', '&#8592; Previous') if i > 0 else '    <span></span>\n'
    nxt = link(posts[i + 1], 'seuraava', 'Next &#8594;') if i + 1 < len(posts) else ''
    block = f'{START}\n  <nav class="sarjanav">\n{prev}{nxt}  </nav>\n  {END}'

    path = f'posts/{slug}/index.html'
    html = open(path, encoding='utf-8').read()
    if START in html:
        html = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda _: block, html, flags=re.S)
    else:
        head, sep, tail = html.rpartition('  </div>\n')
        html = head + sep + '\n  ' + block + '\n' + tail
    open(path, 'w', encoding='utf-8').write(html)

print(f'{len(posts)} posts linked')
