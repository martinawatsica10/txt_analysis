# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Post-migrate hooks: keep the Txt Analysis workspace and Kanban in sync with the app."""

from __future__ import annotations

import os

import frappe
from frappe.modules.import_file import import_file_by_path

WORKSPACE_REL_PATH = ("workspace", "txt_analysis", "txt_analysis.json")
DASHBOARD_REL_PATH = ("txt_analysis_dashboard", "ta_research_overview", "ta_research_overview.json")
PRINT_FORMAT_REL_PATH = (
	"txt_analysis",
	"print_format",
	"ta_research_content_summary",
	"ta_research_content_summary.json",
)
KANBAN_BOARD_NAME = "TA Research Content Pipeline"


def after_migrate() -> None:
	_backfill_research_content_status()
	_ensure_research_content_kanban()
	_import_standard_workspace()
	_import_standard_dashboard()
	_import_shipped_print_formats()
	frappe.clear_cache()


def _workspace_path() -> str:
	return os.path.join(frappe.get_module_path("txt_analysis"), *WORKSPACE_REL_PATH)


def _import_standard_workspace() -> None:
	path = _workspace_path()
	if os.path.isfile(path):
		import_file_by_path(path, force=True, ignore_version=True)


def _dashboard_path() -> str:
	return os.path.join(frappe.get_module_path("txt_analysis"), "txt_analysis", *DASHBOARD_REL_PATH)


def _import_standard_dashboard() -> None:
	path = _dashboard_path()
	if os.path.isfile(path):
		import_file_by_path(path, force=True, ignore_version=True)


def _print_format_path() -> str:
	return os.path.join(frappe.get_module_path("txt_analysis"), *PRINT_FORMAT_REL_PATH)


def _import_shipped_print_formats() -> None:
	path = _print_format_path()
	if os.path.isfile(path):
		import_file_by_path(path, force=True, ignore_version=True)


def _backfill_research_content_status() -> None:
	if not frappe.db.has_table("tabResearch Content"):
		return
	if not frappe.db.has_column("Research Content", "content_status"):
		return
	frappe.db.sql(
		"""
		update `tabResearch Content`
		set content_status = %s
		where ifnull(content_status, '') = ''
		""",
		("Capture",),
	)


def _ensure_research_content_kanban() -> None:
	if not frappe.db.exists("DocType", "Research Content"):
		return
	if not frappe.db.has_column("Research Content", "content_status"):
		return
	if frappe.db.exists("Kanban Board", KANBAN_BOARD_NAME):
		return
	doc = frappe.new_doc("Kanban Board")
	doc.kanban_board_name = KANBAN_BOARD_NAME
	doc.reference_doctype = "Research Content"
	doc.field_name = "content_status"
	doc.private = 0
	for column_name, indicator in (
		("Capture", "Gray"),
		("Triage", "Blue"),
		("In Analysis", "Orange"),
		("Published", "Green"),
		("Archived", "Gray"),
	):
		doc.append(
			"columns",
			{"column_name": column_name, "status": "Active", "indicator": indicator},
		)
	doc.flags.ignore_permissions = True
	doc.insert()
