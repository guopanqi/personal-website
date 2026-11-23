"""Integrity checks shared by commands; no storage or CLI side effects.

Basic validation is linear. Identity checks compare selected changed records with
all records; only doctor requests the full pairwise audit.
"""
from datetime import date
from collections.abc import Mapping, Iterable
from typing import Any

from .normalize import is_url_valid, normalize_title_key, normalize_url
from .models import normalize_playable_platforms
from .reconcile import title_similarity

IDENTITY_THRESHOLD = 0.82


def check_duplicates(
    rows: list[dict[str, str]],
) -> dict[str, list[tuple[int, str, str]]]:
    link_groups: dict[str, list[tuple[int, str, str]]] = {}
    title_groups: dict[str, list[tuple[int, str, str]]] = {}
    for i, row in enumerate(rows, start=2):
        url = normalize_url(row.get("来源链接", ""))
        if url:
            link_groups.setdefault(url, []).append((i, row["标题"], url))
        norm = normalize_title_key(row.get("标题", ""))
        if norm:
            title_groups.setdefault(norm, []).append((i, row["标题"], url))
    dups: dict[str, list[tuple[int, str, str]]] = {}
    link_dups = {k: v for k, v in link_groups.items() if len(v) > 1}
    title_dups = {k: v for k, v in title_groups.items() if len(v) > 1}
    dups["links"] = list(link_dups.values())
    dups["titles"] = list(title_dups.values())
    return dups


def validate_row(row: dict[str, str], *, label: str) -> list[str]:
    errors: list[str] = []
    collected_date = row.get("收录日期", "").strip()
    source = row.get("收录来源", "").strip()
    post_date = row.get("Gamer520帖子日期", "").strip()
    playable_platforms = row.get("可玩平台", "").strip()
    score = row.get("推荐度", "").strip()
    url = row.get("来源链接", "").strip()
    try:
        date.fromisoformat(collected_date)
    except ValueError:
        errors.append(f"{label}: invalid 收录日期 '{collected_date}'")
    if source not in ("gamer520", "manual"):
        errors.append(f"{label}: invalid 收录来源 '{source}'")
    if source == "gamer520":
        try:
            date.fromisoformat(post_date)
        except ValueError:
            errors.append(f"{label}: invalid Gamer520帖子日期 '{post_date}'")
        if not url:
            errors.append(f"{label}: gamer520 entry has empty 来源链接")
    try:
        normalized_platforms = normalize_playable_platforms(playable_platforms)
        if normalized_platforms != playable_platforms:
            errors.append(f"{label}: invalid platform '{playable_platforms}' (可玩平台须按 PC、Switch、Switch 2 排序)")
    except ValueError:
        errors.append(f"{label}: invalid platform '{playable_platforms}' (可玩平台)")
    if score not in ("1", "2", "3", "4", "5"):
        errors.append(f"{label}: invalid score '{score}'")
    if url and not is_url_valid(url):
        errors.append(f"{label}: invalid 来源链接 '{url[:60]}'")
    if not row.get("标题", "").strip():
        errors.append(f"{label}: empty title")
    return errors


def validate_rows(
    rows: list[dict[str, str]],
    strict: bool = False,
) -> list[str]:
    errors: list[str] = []
    for i, row in enumerate(rows, start=2):
        errors.extend(validate_row(row, label=f"Row {i}"))
    dups = check_duplicates(rows)
    for group in dups["links"]:
        lines = ", ".join(str(x[0]) for x in group)
        errors.append(f"Duplicate link (rows {lines}): {group[0][2]}")
    for group in dups["titles"]:
        lines = ", ".join(str(x[0]) for x in group)
        errors.append(f"Duplicate title (rows {lines}): {group[0][1]}")
    return errors


def identity_candidates(
    rows: list[dict[str, str]],
    reviews: Mapping[tuple[str, str], Mapping[str, str]],
    *,
    targets: Iterable[int] | None = None,
    threshold: float = IDENTITY_THRESHOLD,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return unresolved/same and reviewed-distinct pairs in stable row order.

    targets contains zero-based row indices, or None for a full audit. Visit only
    pairs touching targets: O(K*N), without walking the N*N historical pairs.
    """
    selected = range(len(rows)) if targets is None else sorted(set(targets))
    target_set = None if targets is None else set(selected)
    keys = [normalize_title_key(row.get("标题", "")) for row in rows]
    urls = [normalize_url(row.get("来源链接", "")) for row in rows]
    pending, distinct = [], []
    for left in selected:
        rights = range(left + 1, len(rows)) if targets is None else range(len(rows))
        for right in rights:
            if left == right or (target_set is not None and right in target_set and right < left):
                continue
            a, b = sorted((left, right))
            if not keys[a] or not keys[b] or keys[a] == keys[b] or (urls[a] and urls[a] == urls[b]):
                continue  # Exact duplicates belong to basic validation.
            score = title_similarity(rows[a].get("标题", ""), rows[b].get("标题", ""), min_score=threshold)
            review = reviews.get(tuple(sorted((keys[a], keys[b]))))
            if score < threshold and not (review and review["decision"] == "same"):
                continue
            items = []
            for index in (a, b):
                row = rows[index]
                items.append({"row": index + 2, "date": row.get("收录日期", ""),
                              "playable_platforms": row.get("可玩平台", ""), "title": row.get("标题", ""),
                              "score": row.get("推荐度", ""), "url": row.get("来源链接", "")})
            candidate = {"score": round(score, 3), "items": items}
            if review:
                candidate["review"] = review
            (distinct if review and review["decision"] == "distinct" else pending).append(candidate)
    pending.sort(key=lambda item: item["score"], reverse=True)
    return pending, distinct


def changed_identity_indices(
    before: list[dict[str, str]], after: list[dict[str, str]],
) -> set[int]:
    """Notes/scores never trigger fuzzy work; identity changes do."""
    fields = ("标题", "来源链接", "可玩平台")
    previous = {tuple(row.get(field, "") for field in fields) for row in before}
    return {i for i, row in enumerate(after)
            if tuple(row.get(field, "") for field in fields) not in previous}
