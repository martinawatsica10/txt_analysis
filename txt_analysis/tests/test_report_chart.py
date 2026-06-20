# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Unit tests for frappe-charts payload helpers."""

from __future__ import annotations

from frappe.tests import IntegrationTestCase

from txt_analysis.txt_analysis.report.report_common import report_chart


class TestReportChart(IntegrationTestCase):
	def test_zero_sum_donut_returns_none(self) -> None:
		self.assertIsNone(report_chart(["A", "B"], [0, 0], "donut"))

	def test_single_point_line_returns_none(self) -> None:
		self.assertIsNone(report_chart(["2026-01-01"], [3], "line"))

	def test_non_finite_values_coerced(self) -> None:
		chart = report_chart(["A"], [float("nan")], "bar")
		self.assertIsNotNone(chart)
		values = chart["data"]["datasets"][0]["values"]
		self.assertEqual(values, [0.0])
