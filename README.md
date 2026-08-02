# Piano Journey

This is my opinionated, repertoire-first piano curriculum.

I'm an out-of-practice intermediate pianist who wants to return to playing regularly, enjoy the process, and gradually build toward the music I most want to play. I'm far more motivated by mastering beautiful pieces than by following a generic examination syllabus or working through exercises with no immediate musical reward.

"Beautiful" is intentionally subjective here. This curriculum reflects my own taste: melodic, lyrical, atmospheric, and emotionally expressive piano music, including Chopin, Ravel, Debussy, Yann Tiersen, Philip Glass, Sofiane Pamart, and composers in a similar musical world.

I'm publishing the curriculum in case it is useful to other pianists whose taste overlaps with mine. It is not intended to be comprehensive, objective, or suitable for everyone. If another path speaks to you more strongly, that is not a problem—this repository is simply the path I want to follow.

Feedback and suggestions are welcome. I may adopt them when they make this particular journey better, but I'm not trying to turn the curriculum into a consensus-driven or all-purpose syllabus.

## What guides the journey

- Repertoire I find beautiful is my main source of motivation.
- I introduce technique when the music calls for it.
- I order pieces deliberately rather than simply collecting them.
- I value musical depth more than racing through levels.
- I only recommend scores I can obtain and use legally.

The fuller rationale lives in [PHILOSOPHY.md](PHILOSOPHY.md).

## Sheet-music access

This repository contains my commentary, links, and metadata—not copyrighted scores.

For every recommended piece, I include a direct link to a lawful score on Musicnotes, confirm that it is available through my Musicnotes subscription, and note that I can use the score in forScore Pro. I date each check so readers know when availability was last verified.

## My four-tool setup

I use GitHub to publish the curriculum, Notion to keep my private practice journal, Musicnotes to acquire licensed scores, and forScore as my music stand.

GitHub describes the path; Notion records my experience of walking it. I use GitHub to publish the complete curriculum. My private Notion workspace contains only pieces I have actually begun or deliberately tried, so it does not need to mirror or synchronize with the catalogue.

The [`notion/`](notion/) directory contains a deliberately small, reusable journal seed for anyone who wants the same separation without copying my private notes.

## Repository map

- [Current repertoire](curriculum/repertoire.md) — the generated public sequence and direct score links
- [`curriculum/`](curriculum/) — the ordered learning path
- [`pieces/`](pieces/) — the canonical metadata and notes for individual works
- [`composers/`](composers/) — composer guides and repertoire context
- [`albums/`](albums/) — album-level guides and collections
- [`exports/`](exports/) — generated machine-readable views of the public catalogue
- [`notion/`](notion/) — reusable seed and operating guide for a private practice journal
- [`templates/`](templates/) — reusable contribution templates
- [`resources/`](resources/) — supporting references and learning resources

## One source of truth

Each public piece page owns its title, composer, place in the sequence, difficulty, edition, skills, and verified score access. A small generator derives the public repertoire table, album piece lists, score-access blocks, and [public catalogue export](exports/public-catalog.csv) from those pages.

I commit the derived files so they remain easy to read and reuse. Continuous integration regenerates them independently and rejects a change when the committed results are stale. My private journal is deliberately outside that pipeline. See [CONTRIBUTING.md](CONTRIBUTING.md) for the editing workflow.

## Project status

The first two albums and seven-piece re-entry sequence are now published. I'll extend the curriculum incrementally, checking every entry against my philosophy and sheet-access requirements.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing a change. I welcome suggestions, but inclusion is ultimately my curatorial decision rather than a vote. If your taste differs substantially from mine, you're also welcome to fork the repository and shape a journey of your own.

## License

Unless otherwise noted, the original writing and organization in this repository are licensed under [Creative Commons Attribution 4.0 International](LICENSE.md). Third-party music, scores, artwork, trademarks, and linked materials remain the property of their respective owners.
