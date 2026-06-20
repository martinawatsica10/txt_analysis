# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Remove desk UI export placeholders (Number Card / Dashboard Chart named 'a')."""

from __future__ import annotations

import frappe

PLACEHOLDER_NAMES = ("a", "a-1")


def execute() -> None:
	for name in PLACEHOLDER_NAMES:
		if frappe.db.exists("Number Card", name):
			frappe.delete_doc("Number Card", name, force=True, ignore_missing=True)

	if frappe.db.exists("Dashboard Chart", "a"):
		frappe.delete_doc("Dashboard Chart", "a", force=True, ignore_missing=True)

	frappe.db.commit()
