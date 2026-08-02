# Private Notion companion

I use Notion as my private travel journal for Piano Journey. GitHub publishes the complete map; Notion records what happens only after I start walking a particular part of it.

My **Practice Pieces** database contains pieces I have actually begun or deliberately tried. It does not mirror the public curriculum. Composer, album, order, public difficulty, edition, skills, score links, verification, rationale, and generally useful guidance remain on the linked canonical GitHub page.

## Start playing

The quickest useful setup is:

1. Follow the [setup guide](setup-guide.md).
2. Import the headers-only [`practice-pieces.csv`](practice-pieces.csv).
3. Import the headers-only [`practice-sessions.csv`](practice-sessions.csv).
4. Choose a piece from the [public repertoire](../curriculum/repertoire.md) only when I am ready to begin it.
5. Add its title and canonical GitHub link to Practice Pieces, acquire its licensed score, import it into forScore, and start playing.

The system exists to support piano practice, not replace it. I do not preload every possibility into my private journal.

## What each tool is for

| Tool | Role | Holds |
|---|---|---|
| GitHub | Published map | Complete curriculum, order, albums, public metadata, rationale, guidance, and verified score links |
| Notion | Private travel journal | Only tried pieces: personal progress, dates, reflections, next focus, recordings, ownership, and practice history |
| Musicnotes | Score shop | Licensed acquisition, arrangement previews, edition comparison, and account ownership |
| forScore | Music stand | Licensed PDFs, measure-specific annotations, bookmarks, setlists, page turns, and performance use |

See [the operating model](operating-model.md) for lifecycle and source-of-truth rules.

## Seed files

- [`practice-pieces.csv`](practice-pieces.csv) contains only the minimal Practice Pieces headers. It contains no curriculum rows and creates no fake personal state.
- [`practice-sessions.csv`](practice-sessions.csv) contains only Practice Sessions headers. It carries no workspace-specific relation IDs.
- [`piece-page-template.md`](piece-page-template.md) contains private reflection prompts without copying public catalogue content.
- [`practice-session-template.md`](practice-session-template.md) is a sub-one-minute session prompt.
- [`setup-guide.md`](setup-guide.md) gives the exact manual setup sequence.
- [`operating-model.md`](operating-model.md) explains how information moves among the four tools.

The generated [`exports/public-catalog.csv`](../exports/public-catalog.csv) remains available for analysis, browsing, or people who explicitly want a catalogue copy. It is not the recommended private database and is not intended for ongoing Notion synchronization.

## Privacy boundary

Never commit any of the following to this public repository:

- a private Notion page URL;
- a workspace, database, data-source, or page ID;
- credentials, tokens, or integration secrets;
- personal practice notes or dates;
- ownership or forScore import state;
- personal recordings; or
- copyrighted sheet-music PDFs.

The journal seed requires no fixed Notion IDs, private URLs, credentials, or synchronization service.
