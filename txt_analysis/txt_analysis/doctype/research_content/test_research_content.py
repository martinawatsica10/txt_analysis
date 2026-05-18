# Copyright (c) 2026, Txt Analysis and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]


class IntegrationTestResearchContent(IntegrationTestCase):
	"""
	Integration tests for ResearchContent.
	Use this class for testing interactions between multiple components.
	"""

	def test_related_content_cannot_self_reference(self) -> None:
		rs = frappe.new_doc("Research Source")
		rs.source_name = "TA Test Source SelfRef"
		rs.source_type = "Test"
		rs.link_sources = "https://example.com"
		rs.importance = 1
		rs.country = "US"
		rs.insert()
		doc = frappe.new_doc("Research Content")
		doc.title = "TA Test Content SelfRef"
		doc.content_data = "<p>body</p>"
		doc.source = rs.name
		doc.importance = 1
		doc.insert()
		doc.append("content_relations", {"relation_type": "Same topic", "related_content": doc.name})
		with self.assertRaises(frappe.ValidationError):
			doc.save()
