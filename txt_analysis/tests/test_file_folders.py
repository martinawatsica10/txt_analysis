# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

from __future__ import annotations

import os

import frappe
from frappe.tests import IntegrationTestCase

from txt_analysis.utils.file_folders import ensure_txt_analysis_record_folder


class TestTxtAnalysisFileFolders(IntegrationTestCase):
	def test_ensure_creates_record_folder_under_attachments(self) -> None:
		doc = frappe.new_doc("Research Source")
		doc.source_name = "TA Folder Smoke Source"
		doc.source_type = "Test"
		doc.link_sources = "https://example.com"
		doc.country = "ZZ"
		doc.importance = 1
		doc.insert()
		try:
			expected = os.path.join(
				"Home",
				"Attachments",
				"Txt Analysis",
				"Research Source",
				doc.name,
			)
			self.assertTrue(frappe.db.exists("File", expected))
			self.assertEqual(ensure_txt_analysis_record_folder("Research Source", doc.name), expected)
		finally:
			frappe.delete_doc("Research Source", doc.name, force=True)
