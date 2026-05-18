# Copyright (c) 2026, Txt Analysis and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

EXTRA_TEST_RECORD_DEPENDENCIES = []
IGNORE_TEST_RECORD_DEPENDENCIES = []


class IntegrationTestResearchSource(IntegrationTestCase):
	def test_minimal_insert(self) -> None:
		doc = frappe.new_doc("Research Source")
		doc.source_name = "TA Test Source Minimal"
		doc.source_type = "Test"
		doc.link_sources = "https://example.com/minimal"
		doc.importance = 1
		doc.country = "US"
		doc.insert()
		self.assertTrue(frappe.db.exists("Research Source", doc.name))
		frappe.delete_doc("Research Source", doc.name, force=True)
