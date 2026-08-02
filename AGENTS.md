# Repository guidance for AI collaborators

Help me play before improving the system. Keep repository work focused, and do not let research or organization substitute for practice.

## Sources of truth

- GitHub is the public map: curriculum order, albums, public difficulty, recommended editions, verified score links, rationale, and generally useful guidance.
- Notion is the private travel journal: current status, personal difficulty, ownership and import state, dates, next focus, reflections, recordings, and session history.
- Score providers are libraries or shops. They supply lawful scores; they are not practice journals or music stands.
- forScore is the music stand. It holds acquired PDFs, annotations, bookmarks, setlists, and page-turn setup; it does not include a general sheet-music catalogue.

Preserve private Notion history when public metadata changes. Do not copy private Notion URLs or IDs, personal practice history, credentials, recordings, ownership state, or copyrighted score files into this repository.

## Score-source policy

For every repertoire recommendation:

1. Prefer a free lawful public-domain or Creative Commons PDF from IMSLP, Musopen, Mutopia Project, or an equivalent reputable source.
2. If free editions are unsuitable, compare low-cost reputable paid PDFs.
3. Use Musicnotes or another reputable paid provider when a specific edition, arrangement, engraving standard, copyright status, or contemporary work requires it.

Verify the exact edition or arrangement, legal basis, direct HTTPS link, PDF or supported forScore import path, and verification date. Put free options before paid ones. For Musicnotes, record Pro Credit eligibility without implying that a subscription provides unlimited catalogue access. Treat community marketplace editions as variable-quality arrangements and inspect their previews and metadata carefully.

## Repository workflow

Piece front matter is canonical. Do not edit `CURRICULUM.md` or generated blocks directly. After changing piece or album data, run:

```sh
python3 scripts/generate.py
python3 scripts/generate.py --check
```

Keep filenames stable after publication. Use my first-person voice for taste, philosophy, and editorial decisions. Keep factual access metadata neutral and dated.
