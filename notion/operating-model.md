# Operating model

Use this mental model:

- **GitHub = published map**
- **Notion = private travel journal**
- **Musicnotes = score shop**
- **forScore = music stand**

The durable rule is: **GitHub describes every path I may take; Notion records only the paths I actually begin or deliberately try.**

## Source-of-truth rules

1. GitHub contains the complete public curriculum and every piece I may play.
2. Canonical piece pages own title, composer, album, order, public difficulty, edition, skills, verified score access, public rationale, generally useful guidance, progression, and readiness criteria.
3. Notion contains only pieces I have started, practiced, or deliberately tried as private experiments.
4. Practice Pieces owns personal status, dates, ownership, forScore import state, rating, next focus, private conclusions, and recordings.
5. Practice Sessions owns the chronological record of what happened on a particular day.
6. A private experiment may exist in Notion without entering GitHub.
7. Personal observations do not automatically flow into GitHub. I promote one only after rewriting it as generally useful guidance.
8. Public catalogue changes never require a matching Notion update unless my personal state has changed.
9. No GitHub-to-Notion catalogue synchronization is needed or desired.

The generator derives only public outputs: the curriculum table, album lists, score-access blocks, headings, and `exports/public-catalog.csv`. It does not populate Practice Pieces.

Copyrighted sheet-music PDFs stay in Musicnotes and forScore. They must never be committed to GitHub. Private Notion URLs, workspace IDs, credentials, and synchronization services are neither required nor supported.

## Adding a piece to the public curriculum

1. Research the exact work or arrangement and verify its score access.
2. Add or update the canonical GitHub piece page.
3. Assign its album and curriculum order.
4. Run the generator.
5. Commit the public derived artifacts.
6. Do nothing in Notion yet.

## Starting a piece

Only when I am ready to begin:

1. Read the canonical GitHub piece page.
2. Acquire or confirm the licensed score.
3. Import it into forScore.
4. Create one Practice Pieces row.
5. Link `GitHub Piece` to the canonical page.
6. Set `Status` to `Learning`.
7. Set `Started` and `Next Focus`.

## Public curriculum reorder

Nothing changes in Notion. GitHub remains canonical for the current album and order.

## Difficulty, skill, or edition change

Nothing changes in Notion unless my personal ownership or practice state changes. The linked GitHub page always shows the current public guidance.

## Title correction and stable permalinks

Update the displayed title in the canonical GitHub front matter and run the generator. A published piece-page filename is a stable permalink and should not be renamed merely because the displayed title changes. Existing Practice Pieces rows may keep their historical wording or be corrected manually; no synchronization is required.

## Private experiment

A private experiment may be created in Practice Pieces without entering GitHub. I use the same private status and reflection fields, leave `GitHub Piece` blank, and decide separately whether the work belongs in the public curriculum.

## What belongs where during practice

Use forScore for measure-specific information: fingerings, pedal marks, circled notes, section brackets, page annotations, and performance setlists.

Use the private Notion piece page for durable conclusions: what changed the sound, what removed tension, which interpretation feels right, persistent difficulties, and what needs focused work next.

Use a Practice Session entry for what happened today. Use the Practice Pieces page for what I have learned about the piece overall.
