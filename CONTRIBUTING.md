# Contributing

Thank you for helping me improve The Lyrical Piano Path. I welcome feedback, corrections, and suggestions, but this remains an intentionally personal and opinionated curriculum. A thoughtful suggestion may still fall outside the musical direction I want to follow.

Suggestions are welcome. Broadening the project is not automatically the goal.

## Before proposing a change

1. Read [PHILOSOPHY.md](PHILOSOPHY.md).
2. Search the repository for an existing entry or discussion.
3. Explain how the proposal strengthens this particular sequence—not only why the music is good.
4. For repertoire changes, verify legal sheet access as described below.

## Proposing repertoire

Start from [`templates/piece.md`](templates/piece.md). A proposal should explain:

- why the piece fits my taste and this particular journey;
- the skills and musical ideas it develops;
- what should precede and follow it;
- any edition, arrangement, or version distinctions;
- ordered score options following the source-selection policy below; and
- confirmation that every selected score is a lawful downloadable PDF or has another verified import path into forScore.

### Source-selection policy

Research sources in this order:

1. Free lawful public-domain or Creative Commons PDFs from IMSLP, Musopen, Mutopia Project, or an equivalent reputable library.
2. Low-cost reputable paid PDFs when the free editions are unsuitable.
3. Musicnotes or another reputable paid edition when a specific edition, arrangement, engraving standard, copyright status, or contemporary work requires it.

For public-domain repertoire, the first recommended source must be free. For every option, record the provider, direct edition or PDF link, exact edition or arrangement, legal basis, format, verified forScore import path, and verification date. Compare previews when arrangements differ and flag community-marketplace engraving or metadata that deserves extra scrutiny.

Do not add a piece with an unverified or generic search-results link. If a Musicnotes source is included, record whether the exact listing is eligible for a Pro Credit. Credit eligibility, subscription membership, and catalogue availability do not mean ownership or unlimited access. Note any regional, purchase, download, or import limitation you encounter.

A technically excellent piece may still be excluded because I don't love it, it disrupts the progression, it duplicates another piece's purpose, its available edition is poor, or it simply doesn't belong in the musical world I want to inhabit. Contributors should not expect the curriculum to expand toward every style. If your taste differs substantially from mine, you are welcome to fork the repository and curate your own path.

## Source and generated files

The structured front matter in `pieces/*.md` is the source of truth for piece metadata. Album titles live in the front matter of `albums/*.md`; the prose around each album's generated piece-list markers remains hand-authored.

Published piece filenames are stable permalinks. If a displayed title needs correction, update the canonical `title` field and regenerate the derived heading and links; do not rename the file merely to match the correction.

Do not edit these derived sections or files directly:

- `CURRICULUM.md`;
- content between `BEGIN GENERATED` and `END GENERATED` markers on piece and album pages.

After adding or changing a piece or album, run:

```sh
python3 scripts/generate.py
python3 scripts/generate.py --check
```

The first command updates every derived public artifact. The second is the same validation used by continuous integration. It checks the schema, unique consecutive order, supported editions and skills, free-first ordering for public-domain works, direct HTTPS score links, Musicnotes SKUs and Pro Credit metadata when applicable, dated legal and forScore-import verification, both static headers-only Notion seeds, local Markdown links, and byte-for-byte freshness of every generated output.

`notion/practice-pieces.csv` is intentionally a static, headers-only setup file. Do not populate it from the catalogue. Adding or reordering public repertoire requires no corresponding Notion change; a private Practice Pieces row is created only when I actually begin or deliberately try something.

## Copyright

Do not commit sheet-music files, scans, recordings, cover art, or other copyrighted material unless you own the rights and clearly document the applicable license. Link to lawful sources instead.

Short factual metadata and original commentary are welcome. Quotations should be rare, necessary, properly attributed, and legally permissible.

## Making a pull request

- Keep each change focused.
- Use clear filenames and headings.
- Check all links.
- Regenerate derived artifacts and confirm the generated-files check passes.
- Describe the musical or structural reason for the change.
- Mention anything that remains uncertain or unverified.

By contributing original material, you agree that it may be distributed under the repository's [CC BY 4.0 license](LICENSE.md).
