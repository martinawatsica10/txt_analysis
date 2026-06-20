# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Remove orphaned number cards and rename legacy sum-importance card to ta_* naming."""

from __future__ import annotations

import frappe

from txt_analysis.config.desk import NUMBER_CARD_SUM_IMPORTANCE

_LEGACY_ORPHAN = "Average of Source_importance"
_LEGACY_SUM = "Sum of Source_importance"


def execute() -> None:
	if frappe.db.exists("Number Card", _LEGACY_ORPHAN):
		frappe.delete_doc("Number Card", _LEGACY_ORPHAN, force=True, ignore_missing=True)

	if frappe.db.exists("Number Card", _LEGACY_SUM):
		if frappe.db.exists("Number Card", NUMBER_CARD_SUM_IMPORTANCE):
			frappe.delete_doc("Number Card", _LEGACY_SUM, force=True, ignore_missing=True)
		else:
			frappe.rename_doc("Number Card", _LEGACY_SUM, NUMBER_CARD_SUM_IMPORTANCE, force=True)

	frappe.db.commit()
