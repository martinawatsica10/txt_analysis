# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class ResearchSource(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		accounts: DF.SmallText | None
		city: DF.Data | None
		country: DF.Data
		date_entry: DF.Date | None
		description: DF.TextEditor | None
		importance: DF.Float
		link_sources: DF.SmallText
		note: DF.Text | None
		ownership: DF.Data | None
		source_name: DF.Data
		source_type: DF.Data
	# end: auto-generated types

	def after_rename(self, old: str, new: str, merge: bool = False) -> None:
		if merge:
			return
		from txt_analysis.utils.file_folders import rename_txt_analysis_record_folder

		rename_txt_analysis_record_folder(self.doctype, old, new)
