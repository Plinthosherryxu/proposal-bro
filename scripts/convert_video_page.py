#!/usr/bin/env python3
"""Convert a video-only page into a video+article page for SEO indexing.

Usage:
    python3 scripts/convert_video_page.py videos/FILENAME.html content/FILENAME.html

The content file should contain only the <article class="article-content">...</article> block.
"""

import sys
import re
import json
from pathlib import Path


def convert_page(video_path: str, content_path: str) -> None:
    html = Path(video_path).read_text(encoding="utf-8")
    article_html = Path(content_path).read_text(encoding="utf-8")

    # 1. Change og:type from video.other to article
    html = html.replace(
        '<meta property="og:type" content="video.other">',
        '<meta property="og:type" content="article">'
    )

    # 2. Add article:author and article:published_time meta tags after og:type
    # Extract uploadDate from JSON-LD for published_time
    ld_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
    published_date = "2026-01-01"
    if ld_match:
        try:
            ld_data = json.loads(ld_match.group(1))
            published_date = ld_data.get("uploadDate", "2026-01-01")
        except json.JSONDecodeError:
            pass

    article_meta = (
        '<meta property="og:type" content="article">\n'
        '  <meta property="article:author" content="Dr. Yishuang Xu (Sherry)">\n'
        f'  <meta property="article:published_time" content="{published_date}T00:00:00+00:00">'
    )
    html = html.replace('<meta property="og:type" content="article">', article_meta)

    # 3. Add Article JSON-LD schema alongside existing VideoObject
    if ld_match:
        try:
            video_ld = json.loads(ld_match.group(1))
            # Extract page title for article headline
            title_match = re.search(r'<title>(.*?)</title>', html)
            headline = title_match.group(1) if title_match else video_ld.get("name", "")
            # Remove " | 论文Lab" suffix for headline
            headline = re.sub(r'\s*\|\s*论文Lab$', '', headline)

            # Extract meta description
            desc_match = re.search(r'<meta name="description" content="(.*?)"', html)
            description = desc_match.group(1) if desc_match else video_ld.get("description", "")[:200]

            # Extract canonical URL
            canon_match = re.search(r'<link rel="canonical" href="(.*?)"', html)
            page_url = canon_match.group(1) if canon_match else ""

            article_ld = {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": headline,
                "description": description[:200],
                "author": {
                    "@type": "Person",
                    "name": "Dr. Yishuang Xu (Sherry)",
                    "url": "https://sherryxu.com"
                },
                "publisher": {
                    "@type": "Organization",
                    "name": "论文Lab | Proposal Bro",
                    "url": "https://proposalbro.com"
                },
                "datePublished": published_date,
                "dateModified": "2026-12-17",
                "mainEntityOfPage": page_url,
                "image": video_ld.get("thumbnailUrl", [""])[0] if isinstance(video_ld.get("thumbnailUrl"), list) else video_ld.get("thumbnailUrl", ""),
                "video": {
                    "@type": "VideoObject",
                    "name": video_ld.get("name", ""),
                    "embedUrl": video_ld.get("embedUrl", ""),
                    "thumbnailUrl": video_ld.get("thumbnailUrl", ""),
                    "uploadDate": video_ld.get("uploadDate", ""),
                    "duration": video_ld.get("duration", "")
                }
            }

            # Build the combined JSON-LD: keep original VideoObject, add Article
            new_ld_block = (
                '<script type="application/ld+json">' +
                json.dumps(video_ld, ensure_ascii=False) +
                '</script>\n  <script type="application/ld+json">' +
                json.dumps(article_ld, ensure_ascii=False) +
                '</script>'
            )
            html = html.replace(
                '<script type="application/ld+json">' + ld_match.group(1) + '</script>',
                new_ld_block
            )
        except (json.JSONDecodeError, KeyError):
            pass

    # 4. Replace .video-desc div with article content
    # Match the video-desc div and its contents
    desc_pattern = re.compile(
        r'<div class="video-desc">.*?</div>\s*',
        re.DOTALL
    )
    # Find where video-desc is and replace it with article content
    match = desc_pattern.search(html)
    if match:
        html = html[:match.start()] + article_html + '\n\n      ' + html[match.end():]
    else:
        # Fallback: insert before tags-list
        tags_pos = html.find('<div class="tags-list">')
        if tags_pos != -1:
            html = html[:tags_pos] + article_html + '\n\n      ' + html[tags_pos:]

    Path(video_path).write_text(html, encoding="utf-8")
    print(f"✅ Converted: {video_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <video_html> <content_html>")
        sys.exit(1)
    convert_page(sys.argv[1], sys.argv[2])
