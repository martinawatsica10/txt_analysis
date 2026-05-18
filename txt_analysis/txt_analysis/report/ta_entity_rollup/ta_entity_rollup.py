# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import re
from collections import Counter

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import analyst_field_guide, report_chart, report_filters

_TOKEN = re.compile(r"[,;\n]+")


def _analysis_filters(fieldname: str, f: frappe._dict) -> list:
	conditions: list = [[fieldname, "is", "set"]]
	if f.get("from_date"):
		conditions.append(["date_analysis", ">=", f.get("from_date")])
	if f.get("to_date"):
		conditions.append(["date_analysis", "<=", f.get("to_date")])
	return conditions


def _count_tokens(fieldname: str, f: frappe._dict) -> Counter[str]:
	rows = frappe.get_all(
		"Content Analysis",
		filters=_analysis_filters(fieldname, f),
		pluck=fieldname,
		limit_page_length=0,
	)
	cnt: Counter[str] = Counter()
	for val in rows:
		if not val:
			continue
		for part in _TOKEN.split(str(val)):
			t = part.strip()
			if len(t) > 1:
				cnt[t] += 1
	return cnt


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"Entity roll-up (people, places, sides)",
		[
			"Tokens are split on commas, semicolons, and newlines (same rules as desk autocomplete).",
			"Filter by analysis date range and category; set minimum mentions to trim noise.",
			"Use the chart for the top entities; scroll the grid for the long tail.",
		],
	)
	columns = [
		{"label": _("Category"), "fieldname": "category", "fieldtype": "Data", "width": 100},
		{"label": _("Entity"), "fieldname": "entity", "fieldtype": "Data", "width": 220},
		{"label": _("Mentions"), "fieldname": "mentions", "fieldtype": "Int", "width": 100},
	]

	category = (f.get("entity_category") or "All").strip()
	min_mentions = max(1, cint(f.get("min_mentions") or 1))
	top_n = max(50, min(cint(f.get("top_n") or 500), 5000))

	blocks: list[tuple[Counter[str], str]] = []
	if category in ("", "All"):
		blocks = [
			(_count_tokens("list_names_people", f), _("People")),
			(_count_tokens("list_names_places", f), _("Places")),
			(_count_tokens("list_sides", f), _("Sides")),
		]
	elif category == "People":
		blocks = [(_count_tokens("list_names_people", f), _("People"))]
	elif category == "Places":
		blocks = [(_count_tokens("list_names_places", f), _("Places"))]
	elif category == "Sides":
		blocks = [(_count_tokens("list_sides", f), _("Sides"))]
	else:
		blocks = [
			(_count_tokens("list_names_people", f), _("People")),
			(_count_tokens("list_names_places", f), _("Places")),
			(_count_tokens("list_sides", f), _("Sides")),
		]

	data: list[list] = []
	for counter, cat in blocks:
		for entity, n in counter.most_common(top_n):
			if n >= min_mentions:
				data.append([cat, entity, n])

	data.sort(key=lambda r: -int(r[2]))

	chart = None
	if data:
		top = data[:14]
		chart = report_chart(
			[f"{r[0]}: {r[1]}"[:48] for r in top],
			[int(r[2]) for r in top],
			"bar",
			dataset_name=_("Mentions"),
		)

	report_summary = [{"label": _("Distinct tokens"), "value": len(data), "datatype": "Int"}]
	return columns, data, message, chart, report_summary
