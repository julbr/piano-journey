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

For every recommended piece, I verify the exact Musicnotes listing, identify whether that listing is eligible for a Musicnotes Pro Credit, and confirm that the acquired score can be imported into forScore. Pro Credit eligibility is one acquisition option; it does not mean a subscription provides unlimited access to the Musicnotes catalogue. I date each check so readers know when access was last verified.

## My four-tool setup

I use GitHub to publish the curriculum, Notion to keep my private practice journal, Musicnotes to acquire licensed scores, and forScore as my music stand.

GitHub describes the path; Notion records my experience of walking it. I use GitHub to publish the complete curriculum. My private Notion workspace contains only pieces I have actually begun or deliberately tried, so it does not need to mirror or synchronize with the catalogue.

The [`notion/`](notion/) directory contains a deliberately small, reusable journal seed for anyone who wants the same separation without copying my private notes.

## Repository map

- [Current curriculum](CURRICULUM.md) — the generated public sequence and direct score links
- [`pieces/`](pieces/) — the canonical metadata and notes for individual works
- [`albums/`](albums/) — album-level guides and collections
- [`notion/`](notion/) — reusable seeds and one complete setup guide for a private practice journal
- [`templates/piece.md`](templates/piece.md) — the reusable piece-entry template
- [`scripts/generate.py`](scripts/generate.py) — generation and repository validation

## One source of truth

Each public piece page owns its title, composer, place in the sequence, difficulty, edition, skills, and verified score access. A small generator derives only the outputs readers use: [CURRICULUM.md](CURRICULUM.md), album piece lists, page headings, and score-access blocks.

I commit those derived sections and files so they remain easy to read. Continuous integration regenerates them independently, validates the headers-only journal seeds and local links, and rejects stale results. My private journal is deliberately outside that pipeline. See [CONTRIBUTING.md](CONTRIBUTING.md) for the editing workflow.

## Project status

The first two albums and seven-piece re-entry sequence are now published. I'll extend the curriculum incrementally, checking every entry against my philosophy and sheet-access requirements.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing a change. I welcome suggestions, but inclusion is ultimately my curatorial decision rather than a vote. If your taste differs substantially from mine, you're also welcome to fork the repository and shape a journey of your own.

## License

Unless otherwise noted, the original writing and organization in this repository are licensed under [Creative Commons Attribution 4.0 International](LICENSE.md). Third-party music, scores, artwork, trademarks, and linked materials remain the property of their respective owners.
