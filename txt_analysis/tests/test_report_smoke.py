# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Smoke-test Script Report ``execute`` functions (empty filters).

Run:  bench --site <site> run-tests --app txt_analysis --module txt_analysis.tests.test_report_smoke
"""

from __future__ import annotations

import importlib

from frappe.tests import IntegrationTestCase

from txt_analysis.txt_analysis.report.report_registry import (
	SCRIPT_REPORT_MODULES,
	run_script_report_smoke,
)


class TestTxtAnalysisReportSmoke(IntegrationTestCase):
	def test_all_script_reports_execute(self) -> None:
		for _title, mod_path in SCRIPT_REPORT_MODULES:
			mod = importlib.import_module(mod_path)
			assert hasattr(mod, "execute"), f"{mod_path} missing execute()"
			run_script_report_smoke(mod.execute, {})
