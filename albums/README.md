# Albums

This directory contains guides to albums or other coherent collections represented in the journey.

An album guide should explain the collection's musical identity, map its included works to their entries in `pieces/`, and clarify whether the journey recommends the complete collection or only selected pieces.

Put observations that connect several works by the same composer in the relevant album guide. Keep observations specific to one work on that piece's page; a separate composer-guide layer is unnecessary.

Album membership and order come from the canonical front matter in `pieces/*.md`. Keep the prose on an album page hand-authored and let `python3 scripts/generate.py` maintain only the heading and piece list between their generated markers. The complete cross-album sequence lives in [CURRICULUM.md](../CURRICULUM.md).
