# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.api.auth import require_desk_user
from txt_analysis.utils.file_folders import get_record_attachment_folder


@frappe.whitelist()
def get_record_attachment_folder_route(doctype: str, name: str) -> dict[str, object]:
	"""Return Desk route to the Frappe File Manager folder for this Txt Analysis record."""
	require_desk_user()
	folder = get_record_attachment_folder(doctype, name)
	if not folder:
		frappe.throw(_("Attachment folder is only available after the document is saved."))
	return {"folder": folder, "route": ["List", "File", *folder.split("/")]}
