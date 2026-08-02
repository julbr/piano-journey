# Pieces

This directory contains one researched entry per recommended work or clearly identified arrangement.

Every entry must use [`templates/piece.md`](../templates/piece.md) and list verified score sources in recommendation order. Prefer a lawful free public-domain or Creative Commons PDF, then a low-cost reputable paid PDF, then Musicnotes or another paid edition when necessary. For each option, record the exact edition or arrangement, legal basis, direct link, format, verification date, and verified forScore import path. Musicnotes options must record Pro Credit eligibility without implying unlimited subscription access. Practical information should remain clear and neutral, while the "Why I chose this piece" section should use the maintainer's first-person voice. Do not store score files in this repository.

Use lowercase, hyphen-separated filenames. Distinguish arrangements when their difficulty or musical content differs substantially.

Once published, a filename is a stable permalink. Correct the displayed `title` in front matter when needed, but do not rename an established file merely to make its slug follow the corrected title.

The structured front matter is canonical. Run `python3 scripts/generate.py` after a change; it updates the visible headings, score-access blocks, album lists, and root [curriculum](../CURRICULUM.md) from that metadata.
