# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""API authentication checks."""

from __future__ import annotations

import frappe
from frappe.tests import IntegrationTestCase

from txt_analysis.api.autocomplete import get_suggestions
from txt_analysis.api.graph import get_research_network
from txt_analysis.api.scale_metrics import get_site_scale_snapshot
from txt_analysis.api.timeline import get_timeline_events


class TestTxtAnalysisAPISecurity(IntegrationTestCase):
	def test_guest_cannot_call_txt_analysis_apis(self) -> None:
		frappe.set_user("Guest")
		with self.assertRaises(frappe.PermissionError):
			get_suggestions()
		with self.assertRaises(frappe.PermissionError):
			get_research_network()
		with self.assertRaises(frappe.PermissionError):
			get_timeline_events()
		with self.assertRaises(frappe.PermissionError):
			get_site_scale_snapshot()
