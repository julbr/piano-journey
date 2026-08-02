#!/usr/bin/env python3
"""Generate and validate public curriculum artifacts from canonical Markdown."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PIECES_DIR = ROOT / "pieces"
ALBUMS_DIR = ROOT / "albums"
PRACTICE_PIECES_CSV = ROOT / "notion" / "practice-pieces.csv"
PRACTICE_SESSIONS_CSV = ROOT / "notion" / "practice-sessions.csv"
LEGACY_NOTION_CATALOG_CSV = ROOT / "notion" / "repertoire.csv"
CURRICULUM_MD = ROOT / "CURRICULUM.md"
FORSCORE_MUSICNOTES_URL = "https://forscore.co/kb/musicnotes/"

GENERATED_SCORE_START = "<!-- BEGIN GENERATED SCORE ACCESS -->"
GENERATED_SCORE_END = "<!-- END GENERATED SCORE ACCESS -->"
GENERATED_PIECES_START = "<!-- BEGIN GENERATED PIECES -->"
GENERATED_PIECES_END = "<!-- END GENERATED PIECES -->"
GENERATED_TITLE_START = "<!-- BEGIN GENERATED TITLE -->"
GENERATED_TITLE_END = "<!-- END GENERATED TITLE -->"

ALLOWED_EDITIONS = {"Easy", "Intermediate", "Original", "Marketplace"}
ALLOWED_SKILLS = {
    "Arpeggios",
    "Broken Chords",
    "Color",
    "Endurance",
    "Hand Independence",
    "Pedal",
    "Rhythm",
    "Rubato",
    "Voicing",
    "Waltz",
}
PRACTICE_PIECES_COLUMNS = [
    "Piece",
    "GitHub Piece",
    "Status",
    "Sheet Owned",
    "forScore Imported",
    "Started",
    "Last Practiced",
    "Mastered",
    "Favorite",
    "Next Focus",
]
PRACTICE_SESSIONS_COLUMNS = [
    "Session",
    "Date",
    "Pieces",
    "Minutes",
    "Outcome",
    "Key Win",
    "Next Step",
    "Enjoyment",
    "Energy",
]
LOCAL_MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


class SourceError(ValueError):
    """Raised when a canonical Markdown source is invalid."""


@dataclass(frozen=True)
class SourceDocument:
    path: Path
    metadata: dict[str, Any]
    body: str


@dataclass(frozen=True)
class Album:
    path: Path
    slug: str
    title: str
    body: str


@dataclass(frozen=True)
class Piece:
    path: Path
    slug: str
    title: str
    composer: str
    album: str
    order: int
    difficulty: int | float
    edition: str
    skills: tuple[str, ...]
    musicnotes_url: str
    musicnotes_sku: str
    verified_on: str
    body: str


def read_document(path: Path) -> SourceDocument:
    text = path.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, flags=re.DOTALL)
    if not match:
        raise SourceError(f"{relative(path)}: expected JSON-compatible YAML front matter")

    try:
        metadata = json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        raise SourceError(f"{relative(path)}: invalid front matter: {exc}") from exc
    if not isinstance(metadata, dict):
        raise SourceError(f"{relative(path)}: front matter must be an object")

    return SourceDocument(path=path, metadata=metadata, body=match.group(2))


def require(metadata: dict[str, Any], field: str, expected: type, path: Path) -> Any:
    value = metadata.get(field)
    if not isinstance(value, expected) or (expected is str and not value.strip()):
        raise SourceError(f"{relative(path)}: {field!r} must be a non-empty {expected.__name__}")
    return value


def load_albums() -> dict[str, Album]:
    albums: dict[str, Album] = {}
    for path in sorted(ALBUMS_DIR.glob("*.md")):
        if path.name == "README.md":
            continue
        document = read_document(path)
        metadata = document.metadata
        if metadata.get("schema_version") != 1:
            raise SourceError(f"{relative(path)}: unsupported schema_version")
        slug = path.stem
        title = require(metadata, "title", str, path)
        if slug in albums:
            raise SourceError(f"{relative(path)}: duplicate album slug {slug!r}")
        require_markers(document.body, GENERATED_TITLE_START, GENERATED_TITLE_END, path)
        require_markers(document.body, GENERATED_PIECES_START, GENERATED_PIECES_END, path)
        albums[slug] = Album(path=path, slug=slug, title=title, body=document.body)
    if not albums:
        raise SourceError("No canonical album pages found")
    return albums


def load_pieces(albums: dict[str, Album]) -> list[Piece]:
    pieces: list[Piece] = []
    slugs: set[str] = set()
    orders: set[int] = set()

    for path in sorted(PIECES_DIR.glob("*.md")):
        if path.name == "README.md":
            continue
        document = read_document(path)
        metadata = document.metadata
        if metadata.get("schema_version") != 1:
            raise SourceError(f"{relative(path)}: unsupported schema_version")

        slug = path.stem
        title = require(metadata, "title", str, path)
        composer = require(metadata, "composer", str, path)
        album = require(metadata, "album", str, path)
        edition = require(metadata, "edition", str, path)
        verified_on = require(metadata, "verified_on", str, path)
        musicnotes_url = require(metadata, "musicnotes_url", str, path)

        order = metadata.get("order")
        if not isinstance(order, int) or isinstance(order, bool) or order < 1:
            raise SourceError(f"{relative(path)}: 'order' must be a positive integer")
        difficulty = metadata.get("difficulty")
        if (
            not isinstance(difficulty, (int, float))
            or isinstance(difficulty, bool)
            or not 1 <= difficulty <= 5
        ):
            raise SourceError(f"{relative(path)}: 'difficulty' must be between 1 and 5")
        skills = metadata.get("skills")
        if (
            not isinstance(skills, list)
            or not skills
            or any(not isinstance(skill, str) or not skill for skill in skills)
        ):
            raise SourceError(f"{relative(path)}: 'skills' must be a non-empty string array")

        if slug in slugs:
            raise SourceError(f"{relative(path)}: duplicate piece slug {slug!r}")
        if order in orders:
            raise SourceError(f"{relative(path)}: duplicate order {order}")
        if album not in albums:
            raise SourceError(f"{relative(path)}: unknown album {album!r}")
        if edition not in ALLOWED_EDITIONS:
            raise SourceError(f"{relative(path)}: unsupported edition {edition!r}")
        unknown_skills = set(skills) - ALLOWED_SKILLS
        if unknown_skills:
            raise SourceError(f"{relative(path)}: unsupported skills {sorted(unknown_skills)!r}")
        if not musicnotes_url.startswith("https://www.musicnotes.com/sheetmusic/"):
            raise SourceError(f"{relative(path)}: use a direct Musicnotes sheet-music URL")
        sku_match = re.search(r"/(MN\d+)(?:[/?#]|$)", musicnotes_url)
        if not sku_match:
            raise SourceError(f"{relative(path)}: direct Musicnotes URL must end with an MN SKU")
        musicnotes_sku = sku_match.group(1)
        try:
            date.fromisoformat(verified_on)
        except ValueError as exc:
            raise SourceError(f"{relative(path)}: verified_on must be YYYY-MM-DD") from exc
        if metadata.get("musicnotes_pro_credit_eligible") is not True:
            raise SourceError(f"{relative(path)}: Musicnotes Pro Credit eligibility must be verified")
        if metadata.get("forscore_musicnotes_import_verified") is not True:
            raise SourceError(f"{relative(path)}: forScore Musicnotes import must be verified")
        require_markers(document.body, GENERATED_TITLE_START, GENERATED_TITLE_END, path)
        require_markers(document.body, GENERATED_SCORE_START, GENERATED_SCORE_END, path)

        slugs.add(slug)
        orders.add(order)
        pieces.append(
            Piece(
                path=path,
                slug=slug,
                title=title,
                composer=composer,
                album=album,
                order=order,
                difficulty=difficulty,
                edition=edition,
                skills=tuple(skills),
                musicnotes_url=musicnotes_url,
                musicnotes_sku=musicnotes_sku,
                verified_on=verified_on,
                body=document.body,
            )
        )

    if not pieces:
        raise SourceError("No canonical piece pages found")
    pieces = sorted(pieces, key=lambda piece: piece.order)
    expected_orders = list(range(1, len(pieces) + 1))
    actual_orders = [piece.order for piece in pieces]
    if actual_orders != expected_orders:
        raise SourceError(
            f"piece order must be consecutive from 1; found {actual_orders!r}"
        )
    return pieces


def require_markers(body: str, start: str, end: str, path: Path) -> None:
    if body.count(start) != 1 or body.count(end) != 1 or body.index(start) > body.index(end):
        raise SourceError(f"{relative(path)}: expected one ordered {start!r}/{end!r} marker pair")


def replace_generated_block(body: str, start: str, end: str, content: str) -> str:
    before, remainder = body.split(start, 1)
    _, after = remainder.split(end, 1)
    return f"{before}{start}\n{content.rstrip()}\n{end}{after}"


def render_document(path: Path, body: str) -> str:
    metadata_text = path.read_text(encoding="utf-8").split("---\n", 2)[1]
    return f"---\n{metadata_text}---\n{body}"


def render_score_access(piece: Piece) -> str:
    return (
        f"- **Exact Musicnotes listing:** [Musicnotes {piece.musicnotes_sku}]({piece.musicnotes_url})\n"
        "- **Pro Credit eligibility:** Verified as eligible for a Musicnotes Pro Credit. "
        "This does not imply unlimited subscription access.\n"
        f"- **forScore import:** Verified that the acquired score can be imported through "
        f"[forScore's Musicnotes integration]({FORSCORE_MUSICNOTES_URL}).\n"
        f"- **Verified on:** {piece.verified_on}"
    )


def validate_static_notion_seed() -> None:
    if LEGACY_NOTION_CATALOG_CSV.exists():
        raise SourceError(
            "notion/repertoire.csv is obsolete; the private journal starts from the "
            "headers-only notion/practice-pieces.csv seed"
        )
    validate_headers_only_csv(PRACTICE_PIECES_CSV, PRACTICE_PIECES_COLUMNS)
    validate_headers_only_csv(PRACTICE_SESSIONS_CSV, PRACTICE_SESSIONS_COLUMNS)


def validate_headers_only_csv(path: Path, columns: list[str]) -> None:
    if not path.exists():
        raise SourceError(f"{relative(path)} is missing")
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    if rows != [columns]:
        raise SourceError(
            f"{relative(path)} must contain exactly the documented header row "
            "and no catalogue data"
        )


def validate_local_markdown_links() -> None:
    broken: list[str] = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for match in LOCAL_MARKDOWN_LINK.finditer(path.read_text(encoding="utf-8")):
            target = match.group(1).strip()
            if not target or target.startswith("#") or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            target = target.split("#", 1)[0]
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                broken.append(f"{relative(path)} -> {target} (outside repository)")
                continue
            if not resolved.exists():
                broken.append(f"{relative(path)} -> {target}")
    if broken:
        raise SourceError("broken local Markdown links:\n  - " + "\n  - ".join(broken))


def render_curriculum(pieces: list[Piece], albums: dict[str, Album]) -> str:
    lines = [
        "# Curriculum",
        "",
        "<!-- Generated by scripts/generate.py from pieces/*.md and albums/*.md. Do not edit directly. -->",
        "",
        "This is the current public sequence. Piece metadata and verified score access live on each linked piece page.",
        "",
        "| Order | Album | Piece | Composer | Difficulty | Edition | Skills | Score |",
        "|---:|---|---|---|---:|---|---|---|",
    ]
    for piece in pieces:
        difficulty = f"{piece.difficulty:g}" if isinstance(piece.difficulty, float) else str(piece.difficulty)
        lines.append(
            f"| {piece.order} | [{escape_table(albums[piece.album].title)}](albums/{piece.album}.md) "
            f"| [{escape_table(piece.title)}](pieces/{piece.slug}.md) "
            f"| {escape_table(piece.composer)} | {difficulty} | {piece.edition} "
            f"| {escape_table(', '.join(piece.skills))} "
            f"| [Musicnotes]({piece.musicnotes_url}) |"
        )
    lines.extend(
        [
            "",
            "Difficulty is a provisional public estimate on a 1–5 scale, not a promise that every pianist will experience the piece the same way.",
            "",
        ]
    )
    return "\n".join(lines)


def render_album_list(album: Album, pieces: list[Piece]) -> str:
    album_pieces = [piece for piece in pieces if piece.album == album.slug]
    if not album_pieces:
        return "_No pieces are currently assigned to this album._"
    return "\n".join(
        f"{piece.order}. [{piece.title}](../pieces/{piece.slug}.md) — {piece.composer}"
        for piece in album_pieces
    )


def escape_table(value: str) -> str:
    return value.replace("|", "\\|")


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def collect_outputs(pieces: list[Piece], albums: dict[str, Album]) -> dict[Path, str]:
    outputs: dict[Path, str] = {
        CURRICULUM_MD: render_curriculum(pieces, albums),
    }
    for piece in pieces:
        body = replace_generated_block(
            piece.body,
            GENERATED_TITLE_START,
            GENERATED_TITLE_END,
            f"# {piece.title}",
        )
        body = replace_generated_block(
            body,
            GENERATED_SCORE_START,
            GENERATED_SCORE_END,
            render_score_access(piece),
        )
        outputs[piece.path] = render_document(piece.path, body)
    for album in albums.values():
        body = replace_generated_block(
            album.body,
            GENERATED_TITLE_START,
            GENERATED_TITLE_END,
            f"# {album.title}",
        )
        body = replace_generated_block(
            body,
            GENERATED_PIECES_START,
            GENERATED_PIECES_END,
            render_album_list(album, pieces),
        )
        outputs[album.path] = render_document(album.path, body)
    return outputs


def apply_outputs(outputs: dict[Path, str], check: bool) -> list[Path]:
    stale: list[Path] = []
    for path, expected in sorted(outputs.items(), key=lambda item: str(item[0])):
        actual = path.read_text(encoding="utf-8") if path.exists() else None
        if actual == expected:
            continue
        stale.append(path)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8", newline="")
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail instead of writing when generated artifacts are stale",
    )
    args = parser.parse_args()

    try:
        validate_static_notion_seed()
        albums = load_albums()
        pieces = load_pieces(albums)
        stale = apply_outputs(collect_outputs(pieces, albums), args.check)
        if not (args.check and stale):
            validate_local_markdown_links()
    except SourceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.check and stale:
        print("Generated artifacts are stale:", file=sys.stderr)
        for path in stale:
            print(f"  - {relative(path)}", file=sys.stderr)
        print("Run: python3 scripts/generate.py", file=sys.stderr)
        return 1
    if stale:
        print("Updated generated artifacts:")
        for path in stale:
            print(f"  - {relative(path)}")
    else:
        print("Generated artifacts are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
