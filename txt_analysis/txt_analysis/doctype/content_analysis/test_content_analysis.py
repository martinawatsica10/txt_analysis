# Copyright (c) 2026, Txt Analysis and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]


class IntegrationTestContentAnalysis(IntegrationTestCase):
	"""Integration tests for Content Analysis."""

	def test_invalid_content_link_rejected(self) -> None:
		doc = frappe.new_doc("Content Analysis")
		doc.content = "NONEXISTENT-TA-RESEARCH-CONTENT-99999"
		doc.classification = "Test"
		with self.assertRaises(frappe.ValidationError):
			doc.insert()
