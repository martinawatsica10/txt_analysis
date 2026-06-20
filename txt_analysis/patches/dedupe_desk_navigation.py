# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Remove flat auto-generated sidebars and align desk navigation with sectioned sidebar."""

from __future__ import annotations

import frappe

from txt_analysis.config.desk import APP_HOME, WORKSPACE_NAME

CANONICAL_SIDEBAR = WORKSPACE_NAME  # "Txt Analysis"
LEGACY_SIDEBAR = "Txt Analysis"
SIDEBAR_FIXTURE = "txt_analysis_home.json"


def _is_flat_shortcut_sidebar(doc) -> bool:
	"""Auto-generated sidebars from workspace shortcuts have no Section Break rows."""
	if not doc.items:
		return True
	return not any(row.type == "Section Break" for row in doc.items)


def execute() -> None:
	# Drop flat shortcut-only sidebars that collide with the workspace route name.
	if frappe.db.exists("Workspace Sidebar", CANONICAL_SIDEBAR):
		doc = frappe.get_doc("Workspace Sidebar", CANONICAL_SIDEBAR)
		if _is_flat_shortcut_sidebar(doc):
			frappe.delete_doc("Workspace Sidebar", CANONICAL_SIDEBAR, force=True, ignore_missing=True)

	# Legacy sidebar name before route/sidebar alignment.
	if frappe.db.exists("Workspace Sidebar", LEGACY_SIDEBAR):
		frappe.delete_doc("Workspace Sidebar", LEGACY_SIDEBAR, force=True, ignore_missing=True)

	# Remove Link-type desktop icons that duplicate the app tile.
	for name in frappe.get_all(
		"Desktop Icon",
		filters={"app": "txt_analysis", "icon_type": "Link"},
		pluck="name",
	):
		frappe.delete_doc("Desktop Icon", name, force=True, ignore_missing=True)

	if frappe.db.exists("Desktop Icon", "Txt Analysis"):
		frappe.db.set_value(
			"Desktop Icon",
			"Txt Analysis",
			{
				"sidebar": CANONICAL_SIDEBAR,
				"link_to": CANONICAL_SIDEBAR,
				"link_type": "Workspace Sidebar",
				"link": APP_HOME,
			},
		)

	frappe.db.commit()
