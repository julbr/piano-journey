# Notion setup guide

This is a manual setup by design. It creates a private practice journal without storing workspace-specific IDs or credentials in GitHub.

CSV import may not create relations, views, select options, or final property types automatically. Check each property after import.

## 1. Create the private home page

Create a private Notion page called **Piano Journey**. Keep it private unless you deliberately choose to share it.

## 2. Import the Repertoire seed

On the Piano Journey page, import [`repertoire.csv`](repertoire.csv) as a new database named **Repertoire**.

Configure the imported properties:

| Property | Type |
|---|---|
| Piece | Title |
| Composer | Text |
| Album | Select |
| Order | Number |
| Status | Select |
| Difficulty | Number |
| Edition | Select |
| Skills | Multi-select |
| Musicnotes Link | URL |
| GitHub Piece | URL |
| Public Curriculum | Checkbox |

The public difficulty values are provisional estimates on a 1–5 scale. Personal difficulty experience belongs in private notes, not in the public seed.

Add these private properties manually:

| Property | Type |
|---|---|
| Sheet Owned | Checkbox |
| forScore Imported | Checkbox |
| Started | Date |
| Last Practiced | Date |
| Mastered | Date |
| Favorite | Number |
| Next Focus | Text |

Leave the private properties blank until real practice gives them meaning.

## 3. Configure the options

Create these **Album** options:

- `00 — Homecoming`
- `01 — Flow`
- `02 — Independence`
- `03 — Color`
- `04 — Romantic Singing`
- `05 — Pamart Runway`
- `Someday`

Create these **Status** options:

- `Upcoming`
- `Learning`
- `Polishing`
- `Ready`
- `Resting`
- `Dropped`

Create these **Edition** options:

- `Easy`
- `Intermediate`
- `Original`
- `Marketplace`

Create these **Skills** options:

- `Voicing`
- `Pedal`
- `Broken Chords`
- `Hand Independence`
- `Rhythm`
- `Rubato`
- `Arpeggios`
- `Waltz`
- `Color`
- `Endurance`

If Notion imports a comma-separated Skills cell as plain text, change the property to Multi-select and split the listed values into separate options.

## 4. Create the Repertoire views

Create a table view called **Curriculum**:

- sort `Order` ascending;
- show `Piece`, `Composer`, `Album`, `Status`, `Difficulty`, `Edition`, `Musicnotes Link`, `Sheet Owned`, `forScore Imported`, and `Next Focus`.

Create a list view called **Current Practice**:

- filter where `Status` is `Learning` or `Polishing`;
- sort `Order` ascending;
- show `Piece`, `Composer`, `Status`, `Next Focus`, and `Last Practiced`.

## 5. Create Practice Sessions

Import [`practice-sessions.csv`](practice-sessions.csv) as a second database called **Practice Sessions**. The file contains headers only.

Configure its properties:

| Property | Type |
|---|---|
| Session | Title |
| Date | Date |
| Pieces | Relation to Repertoire |
| Minutes | Number |
| Outcome | Select |
| Key Win | Text |
| Next Step | Text |
| Enjoyment | Number |
| Energy | Number |

If Notion will not convert the imported `Pieces` text property, create a new Relation property pointing to Repertoire and remove the unused text property. Do not try to encode a relation with copied database IDs.

Add a `Recording` property manually with type **Files & media**.

Create these **Outcome** options:

- `Breakthrough`
- `Progress`
- `Maintenance`
- `Frustrating`

Create a table view called **Recent Sessions**:

- sort `Date` descending;
- show `Session`, `Date`, `Pieces`, `Minutes`, `Outcome`, `Key Win`, `Next Step`, `Enjoyment`, and `Energy`.

## 6. Add page templates

Create a Repertoire database template from [`piece-page-template.md`](piece-page-template.md). Create a Practice Sessions database template from [`practice-session-template.md`](practice-session-template.md).

## 7. Add dashboard navigation

On the Piano Journey page, add links to:

- Curriculum;
- Current Practice;
- Recent Sessions; and
- a button or shortcut for a new practice session.

## 8. Start playing

The seed marks **Gymnopédie No. 1** as `Learning`. If you prefer another starting point, mark that piece `Learning` and return Gymnopédie to `Upcoming`.

1. Open the verified [Gymnopédie No. 1 piano solo on Musicnotes](https://www.musicnotes.com/sheetmusic/erik-satie/gymnop%C3%A9die-no-1/MN0082159), or the linked score for your chosen active piece.
2. Purchase it or confirm that it is already in your Musicnotes account.
3. In forScore, open **Tools → Services → Musicnotes**, sign in, and download the purchase. The [official forScore instructions](https://forscore.co/kb/musicnotes/) describe this workflow.
4. Open the score and play.

Do this before polishing every field or view. The shortest path from setup to sound is the correct path.
