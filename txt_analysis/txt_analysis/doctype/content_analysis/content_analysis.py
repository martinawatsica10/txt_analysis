# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class ContentAnalysis(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		classification: DF.Data | None
		content: DF.Link
		date_analysis: DF.Datetime | None
		list_coordinates: DF.SmallText | None
		list_names_people: DF.Text | None
		list_names_places: DF.Text | None
		list_sides: DF.Text | None
	# end: auto-generated types

	def validate(self) -> None:
		if self.content and not frappe.db.exists("Research Content", self.content):
			frappe.throw(_("Research Content {0} does not exist.").format(frappe.bold(self.content)))
