# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Smoke tests for Query Reports listed in ``report_registry.QUERY_REPORT_NAMES``."""

from __future__ import annotations

import frappe
from frappe.desk.query_report import get_report_result
from frappe.tests import IntegrationTestCase

from txt_analysis.txt_analysis.report.report_registry import QUERY_REPORT_NAMES


class TestTxtAnalysisQueryReportSmoke(IntegrationTestCase):
	def test_each_registered_query_report_runs(self) -> None:
		for report_name in QUERY_REPORT_NAMES:
			with self.subTest(report=report_name):
				self.assertTrue(
					frappe.db.exists("Report", report_name),
					f"Report {report_name!r} missing — run migrate after pulling reports",
				)
				doc = frappe.get_doc("Report", report_name)
				res = get_report_result(doc, {}) or []
				columns, data = res[0], res[1]
				self.assertIsInstance(columns, list)
				self.assertIsInstance(data, list)
