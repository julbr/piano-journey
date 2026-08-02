# Operating model

Use this mental model:

- **GitHub = published map**
- **Notion = private travel journal**
- **Musicnotes = score shop**
- **forScore = music stand**

The durable rule is: **GitHub describes the path; Notion records the experience of walking it.**

## Source-of-truth rules

1. Public and generally reusable curriculum information belongs in GitHub first.
2. Personal experience, progress, and practice history belong in Notion.
3. A curriculum piece normally enters GitHub before it is added to Notion.
4. Private experimental pieces may be added to Notion without entering the public curriculum.
5. Personal observations do not automatically flow back into GitHub.
6. A private discovery may be promoted to GitHub only after it is rewritten as generally useful curriculum guidance.
7. GitHub wins for album, order, public difficulty, recommended edition, public skills, and verified links.
8. Notion wins for personal status, dates, ownership, import state, rating, next focus, notes, and recordings.
9. The structured front matter in the public piece pages is the canonical copy of reusable repertoire metadata.
10. The repository generator derives the public repertoire table, album lists, and reusable Notion CSV from that metadata.
11. When the public curriculum changes, update existing public metadata in the private Notion database without deleting private history.
12. The CSV generation is automatic, but synchronization into a private Notion workspace remains manual by design.

Copyrighted sheet-music PDFs stay in the licensed acquisition and practice systems. They must never be committed to GitHub. Private Notion URLs and workspace-specific IDs are also never required configuration.

## Adding a curriculum piece

A new piece is researched and accepted into the curriculum:

1. Verify the exact edition and direct sheet link.
2. Add the public metadata and rationale to GitHub.
3. Assign the album and order.
4. Add its public piece page.
5. Run the generator and commit its derived artifacts.
6. Add or import it into Notion as `Upcoming`.
7. Keep ownership, import state, and practice plans private in Notion.

## Personal fingering discovery

During practice, I discover an effective fingering:

1. I mark it directly on the forScore score when it is tied to a specific measure.
2. I record the durable conclusion on the private Notion piece page.
3. I do not automatically modify GitHub.
4. If the insight appears broadly useful, I rewrite it generically and propose it for the public piece page.

## Trying and disliking a piece privately

I try a piece privately and dislike it:

1. I mark it `Dropped` in Notion and keep the private notes.
2. The public curriculum does not automatically change.
3. I evaluate separately whether the experience exposed a structural curriculum flaw or only a personal response at that moment.

## Public curriculum reorder

The public sequence changes:

1. GitHub remains authoritative.
2. I update `Album` and `Order` in Notion.
3. I preserve practice sessions, dates, personal notes, and recordings.

## Finding a better edition

A better edition becomes available:

1. Verify the arrangement and direct link.
2. Update GitHub first, including any edition caution.
3. Update `Musicnotes Link` and `Edition` in Notion.
4. Keep personal practice history unchanged.

## What belongs where during practice

Use forScore for measure-specific information: fingerings, pedal marks, circled notes, section brackets, page annotations, and performance setlists.

Use the private Notion piece page for durable conclusions: what changed the sound, what removed tension, which interpretation feels right, and what needs focused work next.

Use a Practice Session entry for what happened today. Use the piece page for what I have learned about the piece overall.
