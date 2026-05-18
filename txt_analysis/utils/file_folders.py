# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Frappe File folder layout for Txt Analysis records (Desk File Manager integration)."""

from __future__ import annotations

import os
import re

import frappe
from frappe import _

TRACKED_DOCTYPES = frozenset({"Research Content", "Research Source", "Content Analysis"})

_APP_SEGMENT = "Txt Analysis"


def _safe_segment(name: str | None, max_len: int = 80) -> str:
	s = (name or "").strip() or "untitled"
	s = s.replace("/", "-").replace("\\", "-")
	s = re.sub(r"[\x00-\x1f]", "", s)
	if len(s) > max_len:
		s = s[:max_len].rstrip()
	return s or "untitled"


def _type_parent_folder(doctype: str) -> str:
	return os.path.join("Home", "Attachments", _APP_SEGMENT, doctype)


def _record_folder_id(doctype: str, docname: str) -> str:
	return os.path.join(_type_parent_folder(doctype), _safe_segment(docname))


def _ensure_folder(file_name: str, parent: str) -> None:
	folder = frappe.new_doc("File")
	folder.file_name = file_name
	folder.is_folder = 1
	folder.folder = parent
	folder.insert(ignore_permissions=True, ignore_if_duplicate=True)


def ensure_txt_analysis_record_folder(doctype: str, docname: str) -> str | None:
	"""Create Home/Attachments/Txt Analysis/<Doctype>/<record>/ if missing. Returns folder File.name."""
	if doctype not in TRACKED_DOCTYPES or not docname:
		return None
	if str(docname).startswith("new-"):
		return None

	from frappe.core.doctype.file.utils import make_home_folder

	make_home_folder()

	parent = "Home/Attachments"
	_ensure_folder(_APP_SEGMENT, parent)
	parent = os.path.join(parent, _APP_SEGMENT)
	_ensure_folder(doctype, parent)
	parent = _type_parent_folder(doctype)
	_ensure_folder(_safe_segment(docname), parent)

	folder_id = _record_folder_id(doctype, docname)
	return folder_id


def rename_txt_analysis_record_folder(doctype: str, old_name: str, new_name: str) -> None:
	if doctype not in TRACKED_DOCTYPES or not old_name or not new_name:
		return
	old_id = _record_folder_id(doctype, old_name)
	new_id = _record_folder_id(doctype, new_name)
	if old_id == new_id:
		return
	if not frappe.db.exists("File", old_id):
		ensure_txt_analysis_record_folder(doctype, new_name)
		return
	if frappe.db.exists("File", new_id):
		return
	frappe.rename_doc("File", old_id, new_id, force=True, ignore_permissions=True)


def document_on_update(doc, method: str | None = None) -> None:
	if frappe.flags.in_install or getattr(frappe.flags, "in_migrate", False):
		return
	if doc.doctype not in TRACKED_DOCTYPES:
		return
	try:
		folder_id = _record_folder_id(doc.doctype, doc.name)
		if frappe.db.exists("File", folder_id):
			return
		ensure_txt_analysis_record_folder(doc.doctype, doc.name)
	except Exception:
		frappe.log_error(frappe.get_traceback(), _("Txt Analysis: attachment folder ensure failed"))


def get_record_attachment_folder(doctype: str, name: str) -> str | None:
	if not doctype or not name or str(name).startswith("new-"):
		return None
	if doctype not in TRACKED_DOCTYPES:
		frappe.throw(_("Unsupported DocType for Txt Analysis file folders."))
	if not frappe.has_permission(doctype, doc=name):
		frappe.throw(_("Not permitted to access this document."), frappe.PermissionError)
	return ensure_txt_analysis_record_folder(doctype, name)
