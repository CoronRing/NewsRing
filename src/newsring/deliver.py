"""Write a finished digest to its destinations.

The archive is always written, because it is also the history the next run
reads. Everything else is optional and configured in ``[delivery]``.

The static site has two kinds of URL. Each digest has a dated page
(``2026-10-13.html``) that never changes. The newest digest is also published
under fixed names, so other pages can link to "today" once and never update
the link:

========================  =================================================
``today.html``            the newest digest's page
``today.png``             the newest top stories card (1200×630 at 2×)
``news_today.json``       the newest digest as JSON (`render.to_web_json`)
``news_today.md``         the newest digest as Markdown
``broadcast_today.json``  the newest digest as a ready-to-send message
========================  =================================================

``broadcast_today.json`` is how the public mailing list is served without this
repository ever holding an address: the digest is rendered once into it, and
the subscriber service fetches it and sends that one message to everyone on
the list. See `send_broadcast`.
"""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from email.utils import format_datetime
from html import escape
from pathlib import Path
from typing import Any

import httpx

from newsring.card import card_html, render_png
from newsring.config import Config
from newsring.history import list_records, record_path
from newsring.models import DigestRecord
from newsring.render import (
    index_html,
    to_broadcast_json,
    to_email_html,
    to_html,
    to_markdown,
    to_web_json,
)

logger = logging.getLogger(__name__)

CARD_FILE = "today.png"
TODAY_PAGE = "today.html"
FEED_JSON = "news_today.json"
FEED_MARKDOWN = "news_today.md"
BROADCAST_JSON = "broadcast_today.json"
SITEMAP_FILE = "sitemap.xml"
ROBOTS_FILE = "robots.txt"
RSS_FILE = "feed.xml"

#: How many digests the feed carries.
#:
#: A feed reader shows what it is given, and a year of digests in one document
#: helps nobody. Thirty is a month of reading and a few hundred kilobytes.
RSS_LIMIT = 30


class DeliveryError(Exception):
    """A configured destination could not be reached."""


@dataclass(frozen=True, slots=True)
class PublicUrls:
    """Absolute URLs for the newest digest, or None where there is no site URL.

    Attributes:
        page: The newest digest's fixed page.
        dated_page: The newest digest's dated page.
        image: The card.
    """

    page: str | None
    dated_page: str | None
    image: str | None


def public_urls(config: Config, record: DigestRecord, *, has_card: bool) -> PublicUrls:
    """Work out where the newest digest is published."""
    base = config.delivery.public_url
    if not base:
        return PublicUrls(None, None, None)
    return PublicUrls(
        page=base + TODAY_PAGE,
        dated_page=f"{base}{record.date}.html",
        image=base + CARD_FILE if has_card else None,
    )


def write_archive(record: DigestRecord, archive_dir: Path) -> Path:
    """Write ``<date>.json`` and ``<date>.md``, replacing any earlier run for the date.

    Args:
        record: The digest.
        archive_dir: Archive directory, created if missing.

    Returns:
        Path of the JSON record.
    """
    archive_dir.mkdir(parents=True, exist_ok=True)
    path = record_path(archive_dir, record.date)
    path.write_text(record.model_dump_json(indent=2), encoding="utf-8")
    path.with_suffix(".md").write_text(to_markdown(record), encoding="utf-8")
    return path


def write_latest_markdown(
    record: DigestRecord, path: Path, config: Config, *, has_card: bool
) -> None:
    """Write the newest digest to a fixed Markdown file, such as ``news_today.md``.

    Unlike the archive copy, this one shows the card image, since a fixed file
    and a fixed image URL always describe the same day.
    """
    urls = public_urls(config, record, has_card=has_card)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        to_markdown(record, image_url=urls.image, project_url=config.delivery.project_url),
        encoding="utf-8",
    )


def render_card(record: DigestRecord, site_dir: Path, config: Config) -> bool:
    """Render the newest top stories card into the site as ``today.png``.

    Returns:
        True if the image was written. A missing browser or empty headline
        list returns False and leaves no image, rather than a stale one.
    """
    target = site_dir / CARD_FILE
    target.unlink(missing_ok=True)
    if not (config.headlines.enabled and config.headlines.image and record.headlines):
        return False
    html = card_html(
        record.headlines,
        day=date.fromisoformat(record.date),
        project_url=config.delivery.project_url,
    )
    return render_png(html, target)


def _sitemap_xml(records: Sequence[DigestRecord], base: str) -> str:
    """A sitemap listing the index and every dated digest.

    The archive is the reason this site is worth crawling at all — one unique,
    dated page per day, accumulating — and without a sitemap an engine has to
    discover them by following the index, which it may never get around to.
    """
    entries = [(base, records[0].generated_at.date().isoformat() if records else None, "daily")]
    entries += [
        (f"{base}{r.date}.html", r.generated_at.date().isoformat(), "yearly") for r in records
    ]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for url, lastmod, freq in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(url, quote=False)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def _robots_txt(base: str) -> str:
    """Allow everything, and name the sitemap.

    `today.html` is deliberately *not* disallowed: it carries a canonical tag
    pointing at its dated twin, which is the correct way to resolve a duplicate.
    Blocking it instead would stop a crawler ever reading that tag.
    """
    return (
        "# Every digest is public, and every one is kept.\n"
        "User-agent: *\n"
        "Allow: /\n"
        f"\nSitemap: {base}{SITEMAP_FILE}\n"
    )


def _rss_xml(records: Sequence[DigestRecord], base: str, title: str) -> str:
    """An RSS 2.0 feed of the most recent digests.

    Worth more than its size: feed readers and aggregators are how a daily
    publication gets picked up by people who will not remember to visit, and a
    feed is also a crawl signal in its own right.
    """
    items = []
    for record in records[:RSS_LIMIT]:
        url = f"{base}{record.date}.html"
        items.append(
            "    <item>\n"
            f"      <title>{escape(record.title)}</title>\n"
            f"      <link>{escape(url, quote=False)}</link>\n"
            f"      <guid isPermaLink=\"true\">{escape(url, quote=False)}</guid>\n"
            f"      <pubDate>{format_datetime(record.generated_at)}</pubDate>\n"
            f"      <description>{escape(record.intro)}</description>\n"
            "    </item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        f"    <title>{escape(title)}</title>\n"
        f"    <link>{escape(base, quote=False)}</link>\n"
        "    <description>A free daily AI news digest, written each morning "
        "by an open-source agent.</description>\n"
        "    <language>en</language>\n"
        f'    <atom:link href="{escape(base + RSS_FILE, quote=True)}" '
        'rel="self" type="application/rss+xml"/>\n'
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def build_site(archive_dir: Path, site_dir: Path, config: Config) -> int:
    """Rebuild the static site from the whole archive.

    Rebuilding everything keeps the site a pure function of the archive (plus
    today's card, which `render_card` writes first), so a template change
    applies to every past digest too.

    Args:
        archive_dir: Archive to read.
        site_dir: Output directory, created if missing.
        config: The configuration.

    Returns:
        Number of digest pages written.
    """
    records = list_records(archive_dir)
    site_dir.mkdir(parents=True, exist_ok=True)
    has_card = (site_dir / CARD_FILE).exists()
    project = config.delivery.project_url
    newest = records[0] if records else None
    urls = (
        public_urls(config, newest, has_card=has_card) if newest else PublicUrls(None, None, None)
    )
    # Inside the site a relative URL works offline too; absolute ones go in feeds.
    local_image = CARD_FILE if has_card else None

    base = config.delivery.public_url
    feed_url = base + RSS_FILE if base else None

    for record in records:
        is_newest = record is newest
        # Both copies name the dated URL as canonical, so `today.html` hands
        # its ranking to the permanent page instead of competing with it.
        page = to_html(
            record,
            index_href="./",
            image_url=local_image if is_newest else None,
            share_image_url=urls.image if is_newest else None,
            project_url=project,
            canonical=f"{base}{record.date}.html" if base else None,
            feed_url=feed_url,
        )
        (site_dir / f"{record.date}.html").write_text(page, encoding="utf-8")
        if is_newest:
            (site_dir / TODAY_PAGE).write_text(page, encoding="utf-8")

    (site_dir / "index.html").write_text(
        index_html(
            records,
            site_title=config.delivery.site_title,
            image_url=local_image,
            share_image_url=urls.image,
            project_url=project,
            base_url=base,
            feed_url=feed_url,
        ),
        encoding="utf-8",
    )

    # Discovery files. Only written when the site knows its own public URL,
    # because every entry in all three is an absolute URL.
    if base:
        ordered = sorted(records, key=lambda r: r.date, reverse=True)
        (site_dir / SITEMAP_FILE).write_text(_sitemap_xml(ordered, base), encoding="utf-8")
        (site_dir / ROBOTS_FILE).write_text(_robots_txt(base), encoding="utf-8")
        (site_dir / RSS_FILE).write_text(
            _rss_xml(ordered, base, config.delivery.site_title), encoding="utf-8"
        )
    if newest is not None:
        feed = to_web_json(
            newest, page_url=urls.dated_page, image_url=urls.image, project_url=project
        )
        (site_dir / FEED_JSON).write_text(
            json.dumps(feed, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (site_dir / FEED_MARKDOWN).write_text(
            to_markdown(newest, image_url=local_image, project_url=project),
            encoding="utf-8",
        )
        # Published whether or not a broadcast is configured. It is the same
        # digest as the page beside it, costs a few kilobytes, and publishing
        # it unconditionally means the subscriber service can be pointed at any
        # NewsRing site without that site being rebuilt first.
        (site_dir / BROADCAST_JSON).write_text(
            json.dumps(
                to_broadcast_json(
                    newest,
                    subject=f"{config.delivery.email.subject_prefix}{newest.title}",
                    web_url=urls.dated_page,
                    project_url=project,
                ),
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
    (site_dir / ".nojekyll").touch()
    return len(records)


def recipients(config: Config) -> list[str]:
    """Read the email recipients from the environment variable the config names."""
    raw = os.environ.get(config.delivery.email.to_env, "")
    seen: list[str] = []
    for part in raw.replace(";", ",").replace("\n", ",").split(","):
        address = part.strip()
        if address and address.lower() not in (s.lower() for s in seen):
            seen.append(address)
    return seen


def send_email(record: DigestRecord, config: Config, *, has_card: bool) -> list[str]:
    """Send the digest through Emalia, one message per recipient.

    Separate messages keep a mailing list private: nobody sees anyone else's
    address, and one bad address does not stop the rest.

    Args:
        record: The digest.
        config: The configuration; mailbox credentials come from the
            environment under `delivery.email.env_prefix`.
        has_card: Whether today's card was published, for the web link.

    Returns:
        The addresses the message was accepted for.

    Raises:
        DeliveryError: If the ``email`` extra is not installed, no recipient
            is configured, the mailbox cannot be reached, or every send failed.
    """
    settings = config.delivery.email
    to = recipients(config)
    if not to:
        raise DeliveryError(f"email delivery is enabled but {settings.to_env} is empty")
    try:
        from emalia.mail import MailClient
    except ImportError as exc:
        raise DeliveryError(
            "email delivery needs the 'email' extra: uv sync --extra email"
        ) from exc

    urls = public_urls(config, record, has_card=has_card)
    project = config.delivery.project_url
    subject = f"{settings.subject_prefix}{record.title}"
    body = to_markdown(record, project_url=project)
    html = to_email_html(record, web_url=urls.dated_page, project_url=project)

    sent: list[str] = []
    failures: list[str] = []
    try:
        with MailClient.from_env(settings.env_prefix) as client:
            for address in to:
                try:
                    sent += client.send(
                        to=[address], subject=subject, body=body, html_body=html, footer=""
                    )
                except Exception as exc:  # noqa: BLE001 - keep sending to the rest
                    failures.append(f"{address}: {type(exc).__name__}")
                    logger.warning("Email to one recipient failed: %s", type(exc).__name__)
    except Exception as exc:
        raise DeliveryError(f"email delivery failed: {type(exc).__name__}: {exc}") from exc
    if not sent:
        raise DeliveryError("email delivery failed for every recipient: " + "; ".join(failures))
    return sent


def send_broadcast(record: DigestRecord, config: Config) -> dict[str, Any]:
    """Tell the subscriber service that a new digest is published.

    The list of subscribers is deliberately not reachable from here. This sends
    one authenticated request carrying a date; the service fetches
    `BROADCAST_JSON` from the site, substitutes each reader's unsubscribe link,
    and sends. Nothing about who is on the list crosses back, so a public CI
    log sees only counts.

    The date is sent so the service can refuse to send a reader the same
    digest twice: a workflow may be re-run, and a retry should be harmless.

    Args:
        record: The digest that was published.
        config: The configuration; the endpoint and the bearer token come from
            the environment variables `delivery.broadcast` names.

    Returns:
        The service's JSON response, which reports counts and nothing else.

    Raises:
        DeliveryError: If the endpoint or token is unset, or the service could
            not be reached or refused the request.
    """
    settings = config.delivery.broadcast
    url = os.environ.get(settings.url_env, "").strip()
    token = os.environ.get(settings.token_env, "").strip()
    if not url:
        raise DeliveryError(f"broadcast is enabled but {settings.url_env} is empty")
    if not token:
        raise DeliveryError(f"broadcast is enabled but {settings.token_env} is empty")
    try:
        response = httpx.post(
            url,
            json={"date": record.date},
            headers={"Authorization": f"Bearer {token}"},
            timeout=settings.timeout_s,
        )
        response.raise_for_status()
        payload = response.json()
    except httpx.HTTPStatusError as exc:
        # The body can quote the request, so only the status is repeated here.
        raise DeliveryError(
            f"the broadcast service refused: HTTP {exc.response.status_code}"
        ) from exc
    except Exception as exc:  # noqa: BLE001 - any transport failure reads the same
        raise DeliveryError(f"broadcast failed: {type(exc).__name__}") from exc
    return payload if isinstance(payload, dict) else {}
