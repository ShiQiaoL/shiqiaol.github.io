from __future__ import annotations

import html
import json
import os
import re
import sys
import textwrap
import time
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scholarly import scholarly


ROOT = Path(__file__).resolve().parents[1]
PUBLICATIONS_FILE = ROOT / "publications.html"
START_MARKER = "<!-- AUTO-GENERATED:START -->"
END_MARKER = "<!-- AUTO-GENERATED:END -->"
DEFAULT_FETCH_ATTEMPTS = 2
DEFAULT_RETRY_SECONDS = 30


class ScholarFetchError(RuntimeError):
    """Raised when Google Scholar is unavailable after retrying."""


@dataclass(frozen=True)
class Publication:
    title: str
    authors: str
    venue: str
    year: int | None
    url: str | None = None


def require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Required environment variable {name} is not set.")
    return value


def parse_year(raw_year: Any) -> int | None:
    if raw_year is None:
        return None
    match = re.search(r"\d{4}", str(raw_year))
    return int(match.group(0)) if match else None


def first_non_empty(*values: Any) -> str:
    for value in values:
        if value is None:
            continue
        text = str(value).strip()
        if text:
            return text
    return "Venue unavailable"


def fetch_publications(scholar_id: str) -> list[Publication]:
    author = scholarly.search_author_id(scholar_id)
    author = scholarly.fill(author, sections=["publications"])

    publications: list[Publication] = []
    for raw_publication in author.get("publications", []):
        publication = scholarly.fill(raw_publication)
        bib = publication.get("bib", {})
        title = first_non_empty(bib.get("title"), "Untitled publication")
        authors = first_non_empty(bib.get("author"), "Authors unavailable").replace(" and ", ", ")
        venue = first_non_empty(
            bib.get("journal"),
            bib.get("conference"),
            bib.get("booktitle"),
            bib.get("citation"),
            bib.get("publisher"),
            bib.get("venue"),
        )
        raw_url = publication.get("pub_url") or publication.get("eprint_url")
        url = str(raw_url).strip() if raw_url else None
        publications.append(
            Publication(
                title=title,
                authors=authors,
                venue=venue,
                year=parse_year(bib.get("pub_year")),
                url=url,
            )
        )

    publications.sort(
        key=lambda item: (
            item.year or 0,
            item.title.lower(),
        ),
        reverse=True,
    )
    return publications


def parse_positive_int(name: str, default: int) -> int:
    raw_value = os.getenv(name, "").strip()
    if not raw_value:
        return default
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise RuntimeError(f"{name} must be an integer.") from exc
    if value < 1:
        raise RuntimeError(f"{name} must be at least 1.")
    return value


def fetch_publications_with_retries(scholar_id: str) -> list[Publication]:
    attempts = parse_positive_int("SCHOLAR_FETCH_ATTEMPTS", DEFAULT_FETCH_ATTEMPTS)
    retry_seconds = parse_positive_int("SCHOLAR_FETCH_RETRY_SECONDS", DEFAULT_RETRY_SECONDS)
    last_error: Exception | None = None

    for attempt in range(1, attempts + 1):
        try:
            print(f"Fetching Google Scholar publications, attempt {attempt}/{attempts}.")
            return fetch_publications(scholar_id)
        except Exception as exc:  # pragma: no cover - network-dependent path
            last_error = exc
            print(f"Scholar fetch attempt {attempt}/{attempts} failed: {exc}", file=sys.stderr)
            if attempt < attempts:
                time.sleep(retry_seconds)

    raise ScholarFetchError(f"Google Scholar fetch failed after {attempts} attempts.") from last_error


def allow_fetch_failure() -> bool:
    value = os.getenv("ALLOW_SCHOLAR_FETCH_FAILURE", "").strip().lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False

    # Scheduled GitHub-hosted runners are prone to Scholar rate limiting.
    # Manual runs should still fail loudly so configuration problems are visible.
    return os.getenv("GITHUB_EVENT_NAME", "").strip().lower() == "schedule"


def build_scholarly_article_jsonld(item: Publication) -> str:
    author_list = [name.strip() for name in re.split(r",|\band\b", item.authors) if name.strip()]
    data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": item.title,
        "name": item.title,
        "author": [{"@type": "Person", "name": name} for name in author_list],
    }
    if item.year:
        data["datePublished"] = str(item.year)
    if item.venue and item.venue != "Venue unavailable":
        data["isPartOf"] = {"@type": "Periodical", "name": item.venue}
    if item.url:
        data["url"] = item.url
    return json.dumps(data, ensure_ascii=False)


def render_publications(publications: list[Publication]) -> str:
    if not publications:
        return textwrap.dedent(
            """
            <div class="publication-empty">
                <p>No publications were returned from Google Scholar for the configured profile.</p>
            </div>
            """
        ).strip()

    groups: "OrderedDict[str, list[Publication]]" = OrderedDict()
    for publication in publications:
        year_label = str(publication.year) if publication.year else "Undated"
        groups.setdefault(year_label, []).append(publication)

    parts: list[str] = []
    for year, items in groups.items():
        parts.append('<section class="publication-year-group">')
        parts.append(f'    <h2 class="publication-year">{html.escape(year)}</h2>')
        parts.append('    <ol class="publication-list">')
        for item in items:
            parts.append('        <li class="publication-item">')
            if item.url:
                title_html = f'<a href="{html.escape(item.url)}" target="_blank" rel="noopener noreferrer">{html.escape(item.title)}</a>'
            else:
                title_html = html.escape(item.title)
            parts.append(f'            <h3 class="publication-title">{title_html}</h3>')
            parts.append(f'            <p class="publication-authors">{html.escape(item.authors)}</p>')
            parts.append(
                f'            <p class="publication-meta">{html.escape(item.venue)}'
                + (f" · {item.year}" if item.year else "")
                + "</p>"
            )
            jsonld = build_scholarly_article_jsonld(item)
            parts.append(f'            <script type="application/ld+json">{jsonld}</script>')
            parts.append("        </li>")
        parts.append("    </ol>")
        parts.append("</section>")
    return "\n".join(parts)


def update_publications_page(generated_html: str) -> bool:
    content = PUBLICATIONS_FILE.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"(?P<start>[ \t]*{re.escape(START_MARKER)}\r?\n)(?P<body>.*?)(?P<end>[ \t]*{re.escape(END_MARKER)})",
        re.DOTALL,
    )

    match = pattern.search(content)
    if not match:
        raise RuntimeError(f"Could not locate auto-generated block in {PUBLICATIONS_FILE}.")

    end_line = match.group("end")
    indent = end_line[: end_line.index(END_MARKER)]
    replacement = match.group("start") + textwrap.indent(generated_html.strip(), indent) + "\n" + end_line
    updated = content[: match.start()] + replacement + content[match.end() :]

    if updated == content:
        return False

    PUBLICATIONS_FILE.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    scholar_id = require_env("SCHOLAR_ID")

    try:
        publications = fetch_publications_with_retries(scholar_id)
    except ScholarFetchError as exc:
        if allow_fetch_failure():
            print(
                f"Scholar fetch unavailable; leaving {PUBLICATIONS_FILE.name} unchanged. Reason: {exc}",
                file=sys.stderr,
            )
            return 0
        raise

    if not publications:
        message = "Google Scholar returned zero publications; leaving the existing page unchanged."
        if allow_fetch_failure():
            print(message, file=sys.stderr)
            return 0
        raise RuntimeError(message)

    generated_html = render_publications(publications)
    changed = update_publications_page(generated_html)

    if changed:
        print(f"Updated {PUBLICATIONS_FILE.name} with {len(publications)} publications.")
    else:
        print(f"No publication changes detected in {PUBLICATIONS_FILE.name}.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # pragma: no cover - failure path for CLI execution
        print(f"Scholar update failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
