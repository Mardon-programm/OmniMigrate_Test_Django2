# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import re


def slugify_title(title):
    text = title.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s-]+", "-", text)
    return text.strip("-")


def normalize_tags(raw_tags):
    if not raw_tags:
        return []
    parts = [tag.strip().lower() for tag in raw_tags.split(",")]
    seen = set()
    result = []
    for tag in parts:
        if tag and tag not in seen:
            seen.add(tag)
            result.append(tag)
    return result


def format_byline(author, published_at):
    if published_at is None:
        return "%s (draft)" % author
    return "%s — %s" % (author, published_at.strftime("%Y-%m-%d"))
