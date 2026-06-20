# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Shared table identifiers for Txt Analysis reports (MariaDB / Frappe)."""

from typing import Any

import frappe
from frappe import _
from frappe.utils import cint, flt


def report_filters(filters: dict | frappe._dict | None) -> frappe._dict:
	"""Normalize query-report filters (Script Report `execute` argument)."""
	if not filters:
		return frappe._dict()
	if isinstance(filters, frappe._dict):
		return filters
	return frappe._dict(filters)


class SqlWhere:
	"""Parameterized AND clauses for MariaDB reports."""

	def __init__(self) -> None:
		self.conditions: list[str] = []
		self.values: list[Any] = []

	def eq(self, column_sql: str, val: Any) -> None:
		if val is not None and str(val).strip() != "":
			self.conditions.append(f"{column_sql} = %s")
			self.values.append(val)

	def like(self, column_sql: str, val: Any) -> None:
		if val is not None and str(val).strip() != "":
			self.conditions.append(f"{column_sql} LIKE %s")
			self.values.append(f"%{val}%")

	def date_gte(self, column_sql: str, val: Any) -> None:
		if val:
			self.conditions.append(f"DATE({column_sql}) >= %s")
			self.values.append(val)

	def date_lte(self, column_sql: str, val: Any) -> None:
		if val:
			self.conditions.append(f"DATE({column_sql}) <= %s")
			self.values.append(val)

	def gte_number(self, column_sql: str, val: Any) -> None:
		if val is not None and str(val).strip() != "":
			self.conditions.append(f"{column_sql} >= %s")
			self.values.append(flt(val))

	def lte_number(self, column_sql: str, val: Any) -> None:
		if val is not None and str(val).strip() != "":
			self.conditions.append(f"{column_sql} <= %s")
			self.values.append(flt(val))

	def clause(self) -> str:
		if not self.conditions:
			return "1=1"
		return " AND ".join(self.conditions)


TAB_RS = "`tabResearch Source`"
TAB_RC = "`tabResearch Content`"
TAB_CA = "`tabContent Analysis`"
TAB_RCR = "`tabResearch Content Relation`"


def report_chart(
	labels: list,
	values: list,
	chart_type: str = "bar",
	*,
	dataset_name: str = "Count",
	fieldtype: str = "Int",
) -> dict | None:
	"""Build a frappe-charts options dict for Query Report (see query_report.js get_chart_options)."""
	if not labels or not values:
		return None

	safe_values: list[float] = []
	for v in values:
		fv = flt(v)
		if fv != fv or fv in (float("inf"), float("-inf")):  # NaN / inf
			fv = 0.0
		safe_values.append(fv)

	if chart_type == "donut" and sum(abs(x) for x in safe_values) == 0:
		return None
	if chart_type == "line" and len(labels) < 2:
		return None

	return {
		"type": chart_type,
		"data": {
			"labels": labels,
			"datasets": [{"name": _(dataset_name), "values": safe_values}],
		},
		"fieldtype": fieldtype,
	}


def chart_from_sql_rows(
	rows: list,
	*,
	label_index: int = 0,
	value_index: int = 1,
	chart_type: str = "bar",
	limit: int | None = None,
	dataset_name: str = "Count",
) -> dict | None:
	if not rows:
		return None
	if limit is not None:
		rows = rows[:limit]
	labels = [_(str(r[label_index])) for r in rows]
	values = [cint(r[value_index]) for r in rows]
	return report_chart(labels, values, chart_type, dataset_name=dataset_name)


def analyst_field_guide(title: str, lines: list[str]) -> str:
	"""Short HTML blurb shown above Script / Query reports for analysts."""
	items = "".join(f"<li>{_(line)}</li>" for line in lines)
	return f"<div class='small text-muted'><p class='mb-2'><strong>{_(title)}</strong></p><ul class='mb-0'>{items}</ul></div>"
