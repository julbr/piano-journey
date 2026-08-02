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
FORSCORE_PDF_IMPORT_URL = "https://forscore.co/documentation/adding-files/"

GENERATED_SCORE_START = "<!-- BEGIN GENERATED SCORE ACCESS -->"
GENERATED_SCORE_END = "<!-- END GENERATED SCORE ACCESS -->"
GENERATED_PIECES_START = "<!-- BEGIN GENERATED PIECES -->"
GENERATED_PIECES_END = "<!-- END GENERATED PIECES -->"
GENERATED_TITLE_START = "<!-- BEGIN GENERATED TITLE -->"
GENERATED_TITLE_END = "<!-- END GENERATED TITLE -->"

ALLOWED_EDITIONS = {"Easy", "Intermediate", "Original", "Marketplace"}
ALLOWED_COPYRIGHT_STATUSES = {"Copyrighted", "Public domain"}
ALLOWED_SOURCE_ACCESS = {"Free", "Paid"}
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
class ScoreSource:
    provider: str
    url: str
    access: str
    edition: str
    legal_status: str
    format: str
    forscore_import: str
    verified_on: str
    source_page_url: str | None
    musicnotes_sku: str | None
    musicnotes_pro_credit_eligible: bool | None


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
    copyright_status: str
    score_sources: tuple[ScoreSource, ...]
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
        if metadata.get("schema_version") != 2:
            raise SourceError(f"{relative(path)}: unsupported schema_version")

        slug = path.stem
        title = require(metadata, "title", str, path)
        composer = require(metadata, "composer", str, path)
        album = require(metadata, "album", str, path)
        edition = require(metadata, "edition", str, path)
        copyright_status = require(metadata, "copyright_status", str, path)
        score_sources = load_score_sources(metadata, copyright_status, path)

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
        if copyright_status not in ALLOWED_COPYRIGHT_STATUSES:
            raise SourceError(
                f"{relative(path)}: unsupported copyright_status {copyright_status!r}"
            )
        unknown_skills = set(skills) - ALLOWED_SKILLS
        if unknown_skills:
            raise SourceError(f"{relative(path)}: unsupported skills {sorted(unknown_skills)!r}")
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
                copyright_status=copyright_status,
                score_sources=score_sources,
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


def load_score_sources(
    metadata: dict[str, Any], copyright_status: str, path: Path
) -> tuple[ScoreSource, ...]:
    raw_sources = metadata.get("score_sources")
    if not isinstance(raw_sources, list) or not raw_sources:
        raise SourceError(f"{relative(path)}: 'score_sources' must be a non-empty array")

    sources: list[ScoreSource] = []
    seen_urls: set[str] = set()
    paid_source_seen = False
    for index, raw_source in enumerate(raw_sources, start=1):
        if not isinstance(raw_source, dict):
            raise SourceError(
                f"{relative(path)}: score_sources[{index}] must be an object"
            )
        provider = require(raw_source, "provider", str, path)
        url = require(raw_source, "url", str, path)
        access = require(raw_source, "access", str, path)
        source_edition = require(raw_source, "edition", str, path)
        legal_status = require(raw_source, "legal_status", str, path)
        source_format = require(raw_source, "format", str, path)
        forscore_import = require(raw_source, "forscore_import", str, path)
        verified_on = require(raw_source, "verified_on", str, path)

        if access not in ALLOWED_SOURCE_ACCESS:
            raise SourceError(
                f"{relative(path)}: score_sources[{index}] has unsupported access {access!r}"
            )
        if paid_source_seen and access == "Free":
            raise SourceError(
                f"{relative(path)}: free score sources must appear before paid sources"
            )
        paid_source_seen = paid_source_seen or access == "Paid"
        if access == "Free" and not re.search(
            r"public[ -]domain|creative commons", legal_status, re.I
        ):
            raise SourceError(
                f"{relative(path)}: free sources must state a public-domain or Creative Commons basis"
            )
        if not url.startswith("https://"):
            raise SourceError(
                f"{relative(path)}: score_sources[{index}] must use a direct HTTPS URL"
            )
        if url in seen_urls:
            raise SourceError(f"{relative(path)}: duplicate score source URL {url!r}")
        seen_urls.add(url)

        source_page_url = raw_source.get("source_page_url")
        if source_page_url is not None and (
            not isinstance(source_page_url, str)
            or not source_page_url.startswith("https://")
        ):
            raise SourceError(
                f"{relative(path)}: score_sources[{index}].source_page_url must be HTTPS"
            )
        try:
            date.fromisoformat(verified_on)
        except ValueError as exc:
            raise SourceError(
                f"{relative(path)}: score_sources[{index}].verified_on must be YYYY-MM-DD"
            ) from exc
        if raw_source.get("forscore_import_verified") is not True:
            raise SourceError(
                f"{relative(path)}: score_sources[{index}] forScore import must be verified"
            )

        musicnotes_sku: str | None = None
        pro_credit_eligible: bool | None = None
        if provider == "Musicnotes":
            if not url.startswith("https://www.musicnotes.com/sheetmusic/"):
                raise SourceError(
                    f"{relative(path)}: Musicnotes sources must use a direct sheet-music URL"
                )
            sku_match = re.search(r"/(MN\d+)(?:[/?#]|$)", url)
            if not sku_match:
                raise SourceError(
                    f"{relative(path)}: direct Musicnotes URL must end with an MN SKU"
                )
            musicnotes_sku = sku_match.group(1)
            pro_credit_eligible = raw_source.get("musicnotes_pro_credit_eligible")
            if not isinstance(pro_credit_eligible, bool):
                raise SourceError(
                    f"{relative(path)}: Musicnotes Pro Credit eligibility must be recorded"
                )
        elif "musicnotes_pro_credit_eligible" in raw_source:
            raise SourceError(
                f"{relative(path)}: Pro Credit eligibility only applies to Musicnotes"
            )

        sources.append(
            ScoreSource(
                provider=provider,
                url=url,
                access=access,
                edition=source_edition,
                legal_status=legal_status,
                format=source_format,
                forscore_import=forscore_import,
                verified_on=verified_on,
                source_page_url=source_page_url,
                musicnotes_sku=musicnotes_sku,
                musicnotes_pro_credit_eligible=pro_credit_eligible,
            )
        )

    if copyright_status == "Public domain" and sources[0].access != "Free":
        raise SourceError(
            f"{relative(path)}: public-domain repertoire must recommend a free source first"
        )
    return tuple(sources)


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
    blocks: list[str] = []
    for index, source in enumerate(piece.score_sources):
        role = "Primary" if index == 0 else "Alternative"
        access = source.access.lower()
        if source.musicnotes_sku:
            link_label = f"Musicnotes {source.musicnotes_sku}"
            import_guide = FORSCORE_MUSICNOTES_URL
        elif source.url.lower().endswith(".pdf"):
            link_label = f"Download {source.format}"
            import_guide = FORSCORE_PDF_IMPORT_URL
        else:
            link_label = f"Open {source.provider}"
            import_guide = FORSCORE_PDF_IMPORT_URL

        lines = [
            f"### {role}: {source.provider} ({access})",
            "",
            f"- **Exact score:** [{link_label}]({source.url})",
            f"- **Edition or arrangement:** {source.edition}",
            f"- **Legal access:** {source.legal_status}",
            f"- **Format:** {source.format}",
            f"- **forScore:** Verified import path: {source.forscore_import}. "
            f"See [forScore's import guidance]({import_guide}).",
        ]
        if source.source_page_url:
            lines.append(
                f"- **Source record:** [{source.provider} edition details]({source.source_page_url})"
            )
        if source.musicnotes_pro_credit_eligible is not None:
            eligibility = "eligible" if source.musicnotes_pro_credit_eligible else "not eligible"
            lines.append(
                f"- **Pro Credit eligibility:** Verified as {eligibility}. This does not imply "
                "unlimited subscription access to the Musicnotes catalogue."
            )
        lines.append(f"- **Verified on:** {source.verified_on}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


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
        primary_source = piece.score_sources[0]
        score_label = f"{primary_source.provider} ({primary_source.access.lower()})"
        lines.append(
            f"| {piece.order} | [{escape_table(albums[piece.album].title)}](albums/{piece.album}.md) "
            f"| [{escape_table(piece.title)}](pieces/{piece.slug}.md) "
            f"| {escape_table(piece.composer)} | {difficulty} | {piece.edition} "
            f"| {escape_table(', '.join(piece.skills))} "
            f"| [{escape_table(score_label)}]({primary_source.url}) |"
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
