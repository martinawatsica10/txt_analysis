# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Separate desk identity from the app launcher tile.

The apps-screen entry uses Desktop Icon name = app_title (\"Txt Analysis\").
Workspace + Link-type desk shortcut must use another document name so they do
not collide on `tabDesktop Icon` with the App-type tile (duplicate primary key).

The main workspace title/label in UI stay \"Txt Analysis\" (see Workspace JSON).

Note: standard desk Link icons often point at a Workspace Sidebar (`link_to` =
sidebar name); that value is preserved when renaming the icon row.
"""

from __future__ import annotations

import frappe

OLD_DESK = "Txt Analysis"
NEW_DESK = "Txt Analysis"


def execute() -> None:
	# Idempotent: fresh sites may already have only NEW_DESK after sync.
	if frappe.db.exists("Workspace", OLD_DESK) and frappe.db.exists("Workspace", NEW_DESK):
		frappe.delete_doc("Workspace", OLD_DESK, force=True, ignore_missing=True)
	elif frappe.db.exists("Workspace", OLD_DESK):
		frappe.rename_doc("Workspace", OLD_DESK, NEW_DESK, force=True)

	for sidebar in frappe.get_all("Workspace Sidebar", filters={"module": "Txt Analysis"}, pluck="name"):
		doc = frappe.get_doc("Workspace Sidebar", sidebar)
		changed = False
		for row in doc.items:
			if row.link_type == "Workspace" and row.link_to == OLD_DESK:
				row.link_to = NEW_DESK
				changed = True
		if changed:
			doc.flags.ignore_links = True
			doc.save(ignore_permissions=True)

	if frappe.db.exists("Desktop Icon", OLD_DESK):
		di = frappe.get_doc("Desktop Icon", OLD_DESK)
		if di.icon_type == "Link":
			if frappe.db.exists("Desktop Icon", NEW_DESK):
				frappe.delete_doc("Desktop Icon", OLD_DESK, force=True, ignore_missing=True)
			else:
				preserved_link_to = di.link_to
				frappe.rename_doc("Desktop Icon", OLD_DESK, NEW_DESK, force=True)
				frappe.db.set_value("Desktop Icon", NEW_DESK, "link_to", preserved_link_to)

	frappe.db.commit()
