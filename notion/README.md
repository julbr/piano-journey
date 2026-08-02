# Private Notion companion

I use Notion as my private travel journal for Piano Journey. GitHub publishes the map; Notion records what happens while I follow it.

The Notion workspace holds personal status, dates, next practice focus, reflections, fingering discoveries, interpretation notes, recordings, ownership state, forScore import state, and chronological practice sessions. Those details stay private. This directory contains only a reusable seed and instructions.

## Start playing

The quickest useful setup is:

1. Follow the [setup guide](setup-guide.md).
2. Import [`repertoire.csv`](repertoire.csv).
3. Mark one piece `Learning`.
4. Acquire its licensed score through the linked Musicnotes listing.
5. Download the purchase into forScore and begin playing.

Do not wait until every property, view, or page looks perfect. The seed is intentionally small because the system exists to support piano practice, not replace it.

## What each tool is for

| Tool | Role | Holds |
|---|---|---|
| GitHub | Published map | Curriculum order, albums, public metadata, rationale, difficulty, skills, edition guidance, and verified score links |
| Notion | Private travel journal | Personal progress, dates, reflections, next focus, recordings, ownership, and practice history |
| Musicnotes | Score shop | Licensed acquisition, arrangement previews, edition comparison, and account ownership |
| forScore | Music stand | Licensed PDFs, annotations, bookmarks, setlists, page turns, and performance use |

See [the operating model](operating-model.md) for the source-of-truth rules and examples.

## Seed files

- [`repertoire.csv`](repertoire.csv) is generated from the canonical public piece pages and contains the first seven curriculum entries. It deliberately excludes private dates, notes, ratings, recordings, ownership, and import state.
- [`practice-sessions.csv`](practice-sessions.csv) contains headers only. It creates no fake history and carries no workspace-specific relation IDs.
- [`piece-page-template.md`](piece-page-template.md) is the private page structure for a repertoire item.
- [`practice-session-template.md`](practice-session-template.md) is a sub-one-minute reflection prompt.
- [`setup-guide.md`](setup-guide.md) gives the exact manual setup sequence.
- [`operating-model.md`](operating-model.md) explains how information moves among the four tools.

Every `GitHub Piece` value is generated from the corresponding public page. Do not edit this CSV directly; change the piece or album front matter and run `python3 scripts/generate.py` instead.

## Privacy boundary

Never commit any of the following to this public repository:

- a private Notion page URL;
- a workspace, database, data-source, or page ID;
- credentials, tokens, or integration secrets;
- personal practice notes or dates;
- ownership or forScore import state;
- personal recordings; or
- copyrighted sheet-music PDFs.

The seed requires no fixed Notion IDs and assumes no automatic synchronization.
