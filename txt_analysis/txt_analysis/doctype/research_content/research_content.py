# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class ResearchContent(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		attachment: DF.Attach | None
		content_data: DF.TextEditor
		date_content: DF.Datetime | None
		importance: DF.Float
		note: DF.Text | None
		source: DF.Link
		title: DF.Data | None
	# end: auto-generated types

	def validate(self) -> None:
		seen: set[str] = set()
		for row in self.get("content_relations") or []:
			other = row.get("related_content")
			if not other:
				continue
			if other == self.name:
				frappe.throw(_("A research content item cannot reference itself in related contents."))
			if other in seen:
				frappe.throw(_("Duplicate related content: {0}").format(other))
			seen.add(other)

	def after_rename(self, old: str, new: str, merge: bool = False) -> None:
		if merge:
			return
		from txt_analysis.utils.file_folders import rename_txt_analysis_record_folder

		rename_txt_analysis_record_folder(self.doctype, old, new)
