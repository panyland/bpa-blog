Turn a finished Markdown draft from drafts/ into a post page, filling in its placeholders. The user writes the posts; do not write or rewrite their prose beyond the approved grammar and fluency edits (Step 1.4).

**Draft:** $ARGUMENTS (a slug or a path, e.g. `the-action-potential` or `drafts/the-action-potential.md`)

The placeholder syntax is documented in `drafts/_template.md`.

---

## Step 1 — Read and check [WAIT FOR APPROVAL]

1. Read the draft. The slug is the file name; the `# heading` is the post title.
2. Find the matching card in `index.html` (`posts/<slug>/index.html`) and note its part (`part-N` class and `Part N · ...` label). If there is no matching card or post folder, stop and ask.
3. List every `[[...]]` placeholder with what you plan to put there:
   - **FORMULA:** the LaTeX you will use, and whether it is block or inline.
   - **IMAGE:** a one-line plan of the figure.
   - **REF:** the full reference you found. Look it up on PubMed with NCBI E-utilities (`esearch.fcgi` then `efetch.fcgi?...&rettype=medline&retmode=text`) or by DOI. Never invent details; if you can't find it, say so.
   - **TODO:** your answer, plus any change to the text you would suggest. Make no change unless the user approves it.
4. Proofread the user's own text and list proposed edits as `original → corrected`, grouped by paragraph:
   - **Spelling and grammar:** typos, agreement, articles, missing words, capitalisation.
   - **Fluency:** awkward or run-on sentences, reworded only as much as needed. Keep the user's meaning, voice, terminology and paragraph structure; do not add content or em dashes.
   - Also flag a mismatch between the `# heading` and the home page card title.

Stop and wait for the user to approve or adjust the list.

---

## Step 2 — Build the page

Rewrite `posts/<slug>/index.html`. Keep the existing `<head>`, header, nav bar and part label. Replace the topic outline (`<ul class="aiheet">`) with the post body. Keep the user's wording exactly, apart from the grammar and fluency edits approved in Step 1; only convert Markdown to HTML and fill placeholders.

```html
  <div class="blogiteksti">
    <h1>POST TITLE</h1>
    <p>Part N · Part name</p>

    <p>...</p>
    <h2>Subheading</h2>
    <p>...</p>

    <figure>
      <img class="tekstikuva" src="fig-1.svg" alt="Short description">
      <figcaption>Figure 1. Caption.</figcaption>
    </figure>

    <h2>References</h2>
    <div class="lahteet">
      <p>Author A, Author B. Title. Journal. Year;volume(issue):pages. doi: ...</p>
    </div>
  </div>
```

**Formulas.** Write them as LaTeX: `\[ ... \]` for a block, `\( ... \)` inline. If the post has any formulas, add KaTeX to `<head>`:

```html
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body)"></script>
```

If the user wrote `$...$` or `$$...$$` themselves, convert them to the `\( \)` / `\[ \]` forms. Otherwise a `$` in normal text, such as a price, would be read as maths.

**Images.** Save each figure as `posts/<slug>/fig-N.svg` (numbered in order), in the same line-art style as the thumbnails (see `tools/thumbs.py`): white background, `#444` strokes, width 3–4, round caps and joins, one accent in the part colour (`COLORS` in `tools/thumbs.py`, same as `.part-N` in `style.css`). Use a wider viewBox when needed (e.g. 600×350). Add text labels in Open Sans at a readable size. Every figure gets a numbered `figcaption`.

**References.** Remove `[[REF: ...]]` markers from the body text and list the references in the order they first appear, formatted as `Author(s). Title. Journal. Year;volume(issue):pages. doi: ...`. Use up to 6 authors, then "et al.".

**Text.** Escape `&`, `<` and `>` in HTML. Use curly or straight quotes as the user wrote them. Do not add em dashes or change punctuation beyond the approved edits.

---

## Step 3 — Check and report

1. Render the page with headless Chromium (`chromium --headless --virtual-time-budget=3000 --window-size=1200,900 --screenshot=... file://...`) at desktop and ~420px width, and look at the screenshots: formulas rendered, figures readable, no overflow.
2. Make sure the home page card links to the post (it should already).
3. Report to the user: the page path, the figures you made, the references you added, your TODO answers, and that the approved grammar edits were applied. Leave the draft file as it is. Don't commit unless asked.
