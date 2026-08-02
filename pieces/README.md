# Pieces

This directory contains one researched entry per recommended work or clearly identified arrangement.

Every entry must use [`templates/piece.md`](../templates/piece.md), link the exact Musicnotes listing, record Musicnotes Pro Credit eligibility without implying unlimited subscription access, and confirm that the acquired score can be imported through forScore's Musicnotes integration. Practical information should remain clear and neutral, while the "Why I chose this piece" section should use the maintainer's first-person voice. Do not store score files in this repository.

Use lowercase, hyphen-separated filenames. Distinguish arrangements when their difficulty or musical content differs substantially.

Once published, a filename is a stable permalink. Correct the displayed `title` in front matter when needed, but do not rename an established file merely to make its slug follow the corrected title.

The structured front matter is canonical. Run `python3 scripts/generate.py` after a change; it updates the visible headings, score-access blocks, album lists, and root [curriculum](../CURRICULUM.md) from that metadata.
