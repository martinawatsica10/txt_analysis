# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Chronological activity feed (legacy desktop Timeline tab parity, Frappe permissions)."""

from __future__ import annotations

import base64
import json
from typing import Any

import frappe
from frappe import _
from frappe.utils import cint, get_datetime, getdate

from txt_analysis.api.auth import require_desk_user

# Max rows loaded per underlying DocType before merge/sort (production safety valve).
_TIMELINE_MAX_PER_TYPE = 8000


def _timeline_limit(limit: int | str | None) -> int:
	return max(1, min(cint(limit, 300), 1000))


def _per_type_fetch_cap(limit_n: int) -> int:
	"""How many rows to pull per DocType (must cover ``limit_n`` after global sort)."""
	return min(max(limit_n * 2, 500), _TIMELINE_MAX_PER_TYPE)


def _first_date(*values: object) -> Any:
	for v in values:
		if v is not None and v != "":
			return v
	return None


def _sort_key(dt_val: Any) -> float:
	try:
		return get_datetime(dt_val).timestamp()
	except Exception:
		return 0.0


def _merge_title_maps(
	doctype: str,
	missing_keys: set[str],
	title_field: str,
	into: dict[str, str],
) -> None:
	if not missing_keys:
		return
	for row in frappe.get_list(
		doctype,
		filters={"name": ["in", list(missing_keys)]},
		fields=["name", title_field],
		limit_page_length=0,
	):
		into[row["name"]] = row.get(title_field) or row["name"]


def _parse_record_types(raw: str | None) -> set[str] | None:
	"""Comma-separated subset of source, content, analysis (case-insensitive)."""
	if raw is None or not str(raw).strip():
		return None
	out = {p.strip().lower() for p in str(raw).split(",") if p.strip()}
	allowed = {"source", "content", "analysis"}
	chosen = out & allowed
	return chosen if chosen else None


def _range_bounds(
	from_date: str | None,
	to_date: str | None,
) -> tuple[float | None, float | None]:
	"""Return inclusive UTC-ish timestamps for filtering ``sort_ts`` (start of from, end of to day)."""
	start_ts: float | None = None
	end_ts: float | None = None
	if from_date and str(from_date).strip():
		try:
			start_ts = get_datetime(f"{getdate(from_date)} 00:00:00").timestamp()
		except Exception:
			start_ts = None
	if to_date and str(to_date).strip():
		try:
			end_ts = get_datetime(f"{getdate(to_date)} 23:59:59").timestamp()
		except Exception:
			end_ts = None
	return start_ts, end_ts


def _build_filtered_timeline_events(
	fetch_limit_hint: int,
	record_types: str | None,
	search: str | None,
	from_date: str | None,
	to_date: str | None,
) -> list[dict[str, Any]]:
	"""Merge sources, contents, analyses; filter; sort newest first. Rows still contain ``sort_ts``."""
	hint = max(1, min(int(fetch_limit_hint or 300), 2500))
	base_cap = _per_type_fetch_cap(hint)
	has_filter = bool(
		(search and str(search).strip())
		or (from_date and str(from_date).strip())
		or (to_date and str(to_date).strip())
		or (record_types and str(record_types).strip())
	)
	cap = min(base_cap * (6 if has_filter else 1), _TIMELINE_MAX_PER_TYPE)

	source_rows = frappe.get_list(
		"Research Source",
		fields=[
			"name",
			"source_name",
			"source_type",
			"link_sources",
			"importance",
			"country",
			"city",
			"description",
			"date_entry",
			"creation",
			"modified",
		],
		limit_page_length=cap,
	)
	content_rows = frappe.get_list(
		"Research Content",
		fields=[
			"name",
			"title",
			"source",
			"content_status",
			"importance",
			"date_content",
			"creation",
			"modified",
		],
		limit_page_length=cap,
	)
	analysis_rows = frappe.get_list(
		"Content Analysis",
		fields=[
			"name",
			"content",
			"classification",
			"date_analysis",
			"creation",
			"modified",
		],
		limit_page_length=cap,
	)

	source_titles = {r["name"]: r.get("source_name") or r["name"] for r in source_rows}
	content_titles = {r["name"]: r.get("title") or r["name"] for r in content_rows}

	needed_sources = {c.get("source") for c in content_rows if c.get("source")}
	_merge_title_maps(
		"Research Source",
		needed_sources - set(source_titles.keys()),
		"source_name",
		source_titles,
	)
	needed_contents = {a.get("content") for a in analysis_rows if a.get("content")}
	_merge_title_maps(
		"Research Content",
		needed_contents - set(content_titles.keys()),
		"title",
		content_titles,
	)

	events: list[dict[str, Any]] = []

	for s in source_rows:
		td = _first_date(s.get("date_entry"), s.get("creation"))
		if not td:
			continue
		events.append(
			{
				"record_type": "source",
				"timeline_date": td,
				"sort_ts": _sort_key(td),
				"label": s.get("source_name") or s["name"],
				"detail": ", ".join(
					filter(
						None,
						[
							s.get("source_type"),
							s.get("city"),
							s.get("country"),
						],
					)
				),
				"primary_doctype": "Research Source",
				"primary_name": s["name"],
				"source_name": s.get("source_name"),
				"content_title": None,
				"classification": None,
			}
		)

	for c in content_rows:
		td = _first_date(c.get("date_content"), c.get("creation"))
		if not td:
			continue
		src_label = source_titles.get(c.get("source") or "") if c.get("source") else ""
		events.append(
			{
				"record_type": "content",
				"timeline_date": td,
				"sort_ts": _sort_key(td),
				"label": c.get("title") or c["name"],
				"detail": ", ".join(
					filter(
						None,
						[
							src_label,
							c.get("content_status"),
						],
					)
				),
				"primary_doctype": "Research Content",
				"primary_name": c["name"],
				"source_name": src_label or None,
				"content_title": c.get("title"),
				"classification": None,
			}
		)

	for a in analysis_rows:
		td = _first_date(a.get("date_analysis"), a.get("creation"))
		if not td:
			continue
		content_name = a.get("content") or ""
		ctitle = content_titles.get(content_name) if content_name else None
		events.append(
			{
				"record_type": "analysis",
				"timeline_date": td,
				"sort_ts": _sort_key(td),
				"label": a.get("classification") or _("Content Analysis"),
				"detail": ctitle or content_name or "",
				"primary_doctype": "Content Analysis",
				"primary_name": a["name"],
				"source_name": None,
				"content_title": ctitle,
				"classification": a.get("classification"),
			}
		)

	events.sort(key=lambda e: (e["sort_ts"], e["primary_name"]), reverse=True)

	types_f = _parse_record_types(record_types)
	needle = (search or "").strip().lower() or None
	start_ts, end_ts = _range_bounds(from_date, to_date)

	filtered: list[dict[str, Any]] = []
	for e in events:
		if types_f and e["record_type"] not in types_f:
			continue
		if needle:
			parts = [
				str(e.get("label") or ""),
				str(e.get("detail") or ""),
				str(e.get("primary_name") or ""),
				str(e.get("classification") or ""),
				str(e.get("content_title") or ""),
				str(e.get("source_name") or ""),
			]
			if needle not in " ".join(parts).lower():
				continue
		ts = float(e["sort_ts"])
		if start_ts is not None and ts < start_ts:
			continue
		if end_ts is not None and ts > end_ts:
			continue
		filtered.append(e)

	return filtered


def _decode_timeline_cursor(raw: str | None) -> int:
	if raw is None or not str(raw).strip():
		return 0
	s = str(raw).strip()
	try:
		pad = (-len(s)) % 4
		if pad:
			s += "=" * pad
		obj = json.loads(base64.urlsafe_b64decode(s.encode("ascii")).decode())
		return max(0, int(obj.get("o", 0)))
	except Exception:
		return 0


def _encode_timeline_cursor(offset: int) -> str:
	return base64.urlsafe_b64encode(json.dumps({"o": offset}).encode()).decode().rstrip("=")


@frappe.whitelist()
def get_timeline_events(
	limit: int | str | None = 300,
	record_types: str | None = None,
	search: str | None = None,
	from_date: str | None = None,
	to_date: str | None = None,
) -> list[dict[str, Any]]:
	"""Return dated research activity (sources, contents, analyses), newest first.

	Each row is one document the user may read (``get_list`` permission). Dates follow
	the desktop Text Analysis Manager timeline: prefer semantic dates
	(``date_analysis`` / ``date_content`` / ``date_entry``), then ``creation``.

	**Optional filters** (for the Activity timeline page):

	- ``record_types``: comma-separated ``source``, ``content``, ``analysis``.
	- ``search``: case-insensitive substring match on label, detail, name, classification.
	- ``from_date`` / ``to_date``: calendar bounds (YYYY-MM-DD) on the event timeline date.

	For **paged** loads (infinite scroll, large sites) use ``get_timeline_events_page`` instead.

	At most ``_TIMELINE_MAX_PER_TYPE`` rows are loaded **per** DocType; if your site
	exceeds that per type, the newest events after sorting may omit very old rows.
	"""
	require_desk_user()
	limit_n = _timeline_limit(limit)
	filtered = _build_filtered_timeline_events(limit_n, record_types, search, from_date, to_date)
	out: list[dict[str, Any]] = []
	for row in filtered[:limit_n]:
		row = dict(row)
		row.pop("sort_ts", None)
		out.append(row)
	return out


@frappe.whitelist()
def get_timeline_events_page(
	page_size: int | str | None = 50,
	cursor: str | None = None,
	fetch_window: int | str | None = 800,
	record_types: str | None = None,
	search: str | None = None,
	from_date: str | None = None,
	to_date: str | None = None,
) -> dict[str, Any]:
	"""Paginated timeline (newest first). Opaque ``cursor`` is an offset into the merged list.

	Response::

	    {
	        "events": [...],
	        "next_cursor": "<str|null>",
	        "has_more": bool,
	        "fetched_total": int,
	        "offset": int,
	    }

	The merged list is bounded by the same per-doctype fetch caps as the single-shot API;
	very deep offsets may exhaust the in-memory window—narrow filters or date ranges if needed.
	"""
	require_desk_user()
	page_n = max(1, min(cint(page_size, 50), 200))
	offset = _decode_timeline_cursor(cursor)
	window = max(200, min(cint(fetch_window, 800), 2500))
	fetch_hint = min(max(window, offset + page_n + 25), 2500)
	filtered = _build_filtered_timeline_events(
		fetch_hint,
		record_types,
		search,
		from_date,
		to_date,
	)
	slice_rows = filtered[offset : offset + page_n]
	has_more = len(filtered) > offset + page_n
	next_c = _encode_timeline_cursor(offset + page_n) if has_more else None

	out_events: list[dict[str, Any]] = []
	for row in slice_rows:
		row = dict(row)
		row.pop("sort_ts", None)
		out_events.append(row)

	return {
		"events": out_events,
		"next_cursor": next_c,
		"has_more": bool(has_more),
		"fetched_total": len(filtered),
		"offset": offset,
	}
