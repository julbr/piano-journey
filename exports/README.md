# Public exports

This directory contains machine-readable views of the public Piano Journey catalogue.

[`public-catalog.csv`](public-catalog.csv) is generated from the canonical front matter in `pieces/*.md` and `albums/*.md`. It is useful for analysis, browsing, or anyone who explicitly wants a catalogue copy. It is not the recommended private practice database and is not intended for ongoing Notion synchronization.

Edit the canonical Markdown sources and run `python3 scripts/generate.py`; do not edit the export directly.
