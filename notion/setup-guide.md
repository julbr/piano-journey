# Notion setup guide

This manual setup creates a minimal private practice journal without mirroring the public GitHub catalogue or storing workspace-specific IDs and credentials in the repository.

CSV import may not create relations, views, select options, or final property types automatically. Check each property after import.

## 1. Create the private home page

Create a private Notion page called **Piano Journey**. I keep it private unless I deliberately choose to share it.

## 2. Create Practice Pieces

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

Add a `Practice Sessions` property manually as a relation to the Practice Sessions database after creating that database in the next step.

Create these **Status** options:

- `Learning`
- `Polishing`
- `Ready`
- `Resting`
- `Dropped`
- `Upcoming` — optional; use it sparingly for a piece I have deliberately committed to start soon, not as a copy of the public curriculum

Practice Pieces intentionally omits Composer, Album, Order, Difficulty, Edition, Skills, Musicnotes Link, and Public Curriculum. That reusable public information remains on the canonical GitHub page linked from each row.

## 3. Create Practice Sessions

Import [`practice-sessions.csv`](practice-sessions.csv) as a second database called **Practice Sessions**. This file also contains headers only.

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

Add a `Recording` property manually with type **Files & media**.

Create these **Outcome** options:

- `Breakthrough`
- `Progress`
- `Maintenance`
- `Frustrating`

## 4. Create the useful views

Create a list or table view in Practice Pieces called **Current Practice**:

- filter where `Status` is `Learning` or `Polishing`;
- sort `Last Practiced` descending;
- show `Piece`, `Status`, `Next Focus`, `Last Practiced`, `Sheet Owned`, and `forScore Imported`.

Create a table view in Practice Sessions called **Recent Sessions**:

- sort `Date` descending;
- show `Session`, `Date`, `Pieces`, `Minutes`, `Outcome`, `Key Win`, `Next Step`, `Enjoyment`, and `Energy`.

## 5. Add page templates

Create a Practice Pieces database template from [`piece-page-template.md`](piece-page-template.md). Create a Practice Sessions database template from [`practice-session-template.md`](practice-session-template.md).

## 6. Add a piece only when beginning it

Do not import the complete curriculum. When I am ready to begin or deliberately try a piece:

1. Read its canonical page in the [public repertoire](../curriculum/repertoire.md).
2. Acquire or confirm the licensed score through the verified link on that page.
3. Import the acquired score into forScore.
4. Create one Practice Pieces row.
5. Copy only the displayed title and canonical `GitHub Piece` URL.
6. Set `Status` to `Learning`.
7. Set `Started` and write one concrete `Next Focus`.

Track ownership, import state, progress, dates, recordings, and personal conclusions privately. Return to GitHub for the current album, order, difficulty, edition, skills, rationale, public guidance, and score verification.

A private experiment may be added without a GitHub link when it has not entered the public curriculum.

## 7. Add dashboard navigation

On the Piano Journey home page, add links to:

- Current Practice;
- Recent Sessions;
- the [public GitHub repertoire](../curriculum/repertoire.md); and
- a button or shortcut for a new practice session.

## 8. Start playing

Open the chosen canonical GitHub page, acquire its linked score, download the purchase through forScore's [Musicnotes integration](https://forscore.co/kb/musicnotes/), and play before refining every field or view.

The shortest path from setup to sound is the correct path.

## Migrating from the earlier Repertoire seed

If I previously imported the full-curriculum seed, I can simplify it without losing private history:

1. Rename the `Repertoire` database to `Practice Pieces`.
2. Keep rows I have actually started, practiced, or deliberately tried.
3. Decide manually whether to remove untouched catalogue-only rows; no script should delete private data.
4. Keep personal status, dates, ownership, forScore state, ratings, next focus, notes, recordings, and session relations.
5. Keep or add the canonical `GitHub Piece` link for public curriculum entries.
6. Remove Composer, Album, Order, Difficulty, Edition, Skills, Musicnotes Link, and Public Curriculum from the private database.
7. Point the Practice Sessions `Pieces` relation to Practice Pieces and preserve the existing session history.

Future public reorders and metadata changes require no private migration. The linked GitHub page remains current.
