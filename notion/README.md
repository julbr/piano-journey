# Private Notion companion

I use Notion as my private travel journal for The Lyrical Piano Path. GitHub publishes the complete map; Notion records what happens only after I start walking a particular part of it.

My **Practice Pieces** database contains pieces I have actually begun or deliberately tried. It does not mirror the public curriculum. Composer, album, order, public difficulty, edition, skills, score links, verification, rationale, and generally useful guidance remain on the linked canonical GitHub page.

## The four-tool model

| Tool | Role | Holds |
|---|---|---|
| GitHub | Published map | Complete curriculum, order, albums, public metadata, rationale, guidance, and verified score links |
| Notion | Private travel journal | Personal progress, dates, reflections, next focus, recordings, ownership, and practice history for pieces I have tried |
| Score libraries and shops | Score sources | Exact lawful PDFs or licensed listings, arrangement and edition details, and account ownership where applicable |
| forScore | Music stand | Acquired PDFs, measure-specific annotations, bookmarks, setlists, page turns, and performance use |

GitHub owns public facts. Practice Pieces owns my current personal state. Practice Sessions owns the chronological record of what happened on a particular day. Public catalogue changes never require a matching Notion update unless my personal state changes, so no GitHub-to-Notion synchronization is needed or desired.

## Included files

- [`practice-pieces.csv`](practice-pieces.csv) contains only the minimal Practice Pieces headers. It contains no curriculum rows and creates no fake personal state.
- [`practice-sessions.csv`](practice-sessions.csv) contains only the Practice Sessions headers. It carries no workspace-specific relation IDs.
- [`piece-page-template.md`](piece-page-template.md) contains private reflection prompts without copying public catalogue content. `Next Focus` remains a database property rather than a duplicated page heading.

## Setup

### 1. Create the private home page

Create a private Notion page called **The Lyrical Piano Path**. Keep it private unless I deliberately choose to share it.

### 2. Create Practice Pieces

Import [`practice-pieces.csv`](practice-pieces.csv) as a database named **Practice Pieces**. The file contains headers only; an empty database is the correct starting state.

Configure the imported properties:

| Property | Type |
|---|---|
| Piece | Title |
| GitHub Piece | URL |
| Status | Select |
| Sheet Owned | Checkbox |
| forScore Imported | Checkbox |
| Started | Date |
| Last Practiced | Date |
| Mastered | Date |
| Favorite | Number |
| Next Focus | Text |

Add a `Practice Sessions` relation after creating the second database below. Create only these **Status** options:

- `Learning`
- `Polishing`
- `Ready`
- `Resting`
- `Dropped`

The public curriculum is already the future queue, so Practice Pieces has no separate future-queue status. A piece enters Notion when I begin or deliberately try it.

### 3. Create Practice Sessions

Import [`practice-sessions.csv`](practice-sessions.csv) as a database named **Practice Sessions**. It also contains headers only.

Configure its properties:

| Property | Type |
|---|---|
| Session | Title |
| Date | Date |
| Pieces | Relation to Practice Pieces |
| Minutes | Number |
| Outcome | Select |
| Key Win | Text |
| Next Step | Text |
| Enjoyment | Number |
| Energy | Number |

If Notion will not convert the imported `Pieces` text property, create a new Relation property pointing to Practice Pieces and remove the unused text property. Enable or rename the reciprocal relation on Practice Pieces as `Practice Sessions`. Do not encode relations with copied database IDs.

Add a `Recording` property manually with type **Files & media**. Create these **Outcome** options:

- `Breakthrough`
- `Progress`
- `Maintenance`
- `Frustrating`

### 4. Create only the useful views

Keep two Practice Pieces views:

- **Current Practice** — filter `Status` to `Learning` or `Polishing`, sort `Last Practiced` descending, and show `Piece`, `Status`, `Next Focus`, `Last Practiced`, `Sheet Owned`, and `forScore Imported`.
- **All Practice Pieces** — an unfiltered record of every piece I have tried.

Create one **Recent Sessions** view in Practice Sessions, sorted by `Date` descending. Show `Session`, `Date`, `Pieces`, `Minutes`, `Outcome`, `Key Win`, `Next Step`, `Enjoyment`, and `Energy`.

### 5. Add one piece template and keep sessions property-first

Create a Practice Pieces database template from [`piece-page-template.md`](piece-page-template.md). The page body begins with `Practice discoveries`; the `Next Focus` property is the single current instruction for the next session.

A normal practice session needs no page template. Fill in the database properties, including `Key Win` and `Next Step`, as a quick historical snapshot. Leave the page body empty unless the session needs longer notes. When useful, add only:

```markdown
## Main friction

## Musical or emotional observation
```

This avoids repeating Pieces, Key Win, Next Step, or Recording in two places.

### 6. Add a piece only when beginning it

Do not import the complete curriculum. When I am ready to begin or deliberately try a piece:

1. Read its canonical page in [CURRICULUM.md](../CURRICULUM.md).
2. Open the first suitable verified score source. Prefer a lawful free public-domain or Creative Commons PDF; use a paid edition only when needed.
3. Import the score as a standard PDF or through the documented provider integration. [forScore accepts standard PDFs](https://forscore.co/documentation/adding-files/), and it can also [download Musicnotes purchases](https://forscore.co/kb/musicnotes/).
4. Create one Practice Pieces row.
5. Copy only the displayed title and canonical `GitHub Piece` URL.
6. Set `Status` to `Learning`.
7. Set `Started` and write one concrete `Next Focus`.

Track ownership, import state, progress, dates, recordings, and personal conclusions privately. Return to GitHub for the current album, order, difficulty, edition, skills, rationale, public guidance, and score verification.

A private experiment may be added without a GitHub link. It begins as `Learning` and can later become `Resting` or `Dropped`.

### 7. Add dashboard navigation and play

On **The Lyrical Piano Path** home page, add links to Current Practice, Recent Sessions, [the public curriculum](../CURRICULUM.md), and a button or shortcut for a new practice session.

Then open the chosen score and play before refining every field or view. The shortest path from setup to sound is the correct path.

## Lifecycle rules

### Adding a piece to the public curriculum

1. Research the exact work or arrangement and verify ordered free-first score options, their legal basis, direct links, and forScore import path. Record Musicnotes Pro Credit eligibility when applicable without implying unlimited catalogue access.
2. Add or update the canonical GitHub piece page.
3. Assign its album and curriculum order.
4. Run the generator.
5. Commit the public derived artifacts.
6. Do nothing in Notion yet.

### Starting a piece

Only when I am ready to begin, I acquire and import the score, create one Practice Pieces row, link its canonical GitHub page, set `Status` to `Learning`, and set `Started` and `Next Focus`.

### Public reorder or metadata change

Nothing changes in Notion when GitHub changes an album, order, public difficulty, skill, or edition. The linked piece page remains canonical.

### Title correction and stable permalinks

Update the displayed title in canonical GitHub front matter and run the generator. A published piece-page filename is a stable permalink and should not be renamed merely because the displayed title changes. Existing private wording may be corrected manually; no synchronization is required.

### Practice information

Use forScore for measure-specific fingerings, pedal marks, circled notes, section brackets, page annotations, and performance setlists.

Use the private piece page for durable conclusions: what changed the sound, what removed tension, which interpretation feels right, persistent difficulties, and personal reflection. Keep the current instruction in the `Next Focus` property.

Use a Practice Session entry for what happened today. `Key Win` and `Next Step` preserve that day's snapshot; the piece's `Next Focus` remains the current instruction.

Personal observations do not automatically flow into GitHub. Promote one only after rewriting it as generally useful guidance.

## Migrating from an earlier full-curriculum seed

1. Rename `Repertoire` to `Practice Pieces`.
2. Preserve rows with personal practice history or deliberate experiments.
3. Remove untouched catalogue-only rows after checking that they contain no private history.
4. Replace any private future queue with the public GitHub curriculum; create a private row only when starting a piece.
5. Keep personal status, dates, ownership, forScore state, ratings, next focus, notes, recordings, and session relations.
6. Keep or add the canonical `GitHub Piece` link for public curriculum entries.
7. Remove Composer, Album, Order, Difficulty, Edition, Skills, public score links, and Public Curriculum from the private database.
8. Point the Practice Sessions `Pieces` relation to Practice Pieces and preserve existing session history.

## Privacy boundary

Never commit a private Notion URL, workspace or database ID, credentials, personal practice notes or dates, ownership state, recordings, or copyrighted sheet-music PDFs to this public repository.

The reusable journal requires no fixed Notion IDs, private URLs, credentials, synchronization service, or copy of the public catalogue.
