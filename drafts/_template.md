# Post title (match the card title on the home page)

Write in normal Markdown: paragraphs, ## subheadings, lists, **bold**, *italics*, tables.
Name the file after the post's folder, e.g. drafts/the-action-potential.md.

Anything you want Claude to fill in goes in double square brackets:

[[FORMULA: Nernst equation for potassium]]
A formula on its own line is shown as a centred block. Inside a sentence,
like the force is [[FORMULA: F = ma]], it stays inline. You can also write
LaTeX yourself with $...$ (inline) or $$...$$ (block).

[[IMAGE: cell membrane with the Na+/K+ pump, sodium out and potassium in]]
Describe what the figure should show. Claude draws it as line art matching the
thumbnails. Add "caption: ..." at the end if you want specific caption text.

You can also use your own image: put the file in posts/<slug>/ and write
![Caption text](my-photo.jpg)

Hodgkin and Huxley measured this in the squid giant axon. [[REF: Hodgkin & Huxley 1952 squid axon]]
A rough pointer is enough (authors + year, title, DOI or PMID). Claude looks up
the full details and adds them to the References list at the end. The body
text stays free of citation marks.

[[TODO: check typical resting potential for skeletal muscle]]
A note or question for Claude. Claude answers it in chat and only changes your
text if you say so.
