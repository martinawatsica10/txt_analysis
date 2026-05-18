# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Smoke tests for all whitelisted txt_analysis API modules."""

from __future__ import annotations

from frappe.tests import IntegrationTestCase

from txt_analysis.api.autocomplete import get_suggestions
from txt_analysis.api.graph import get_research_network
from txt_analysis.api.scale_metrics import get_site_scale_snapshot
from txt_analysis.api.timeline import get_timeline_events, get_timeline_events_page


class TestTxtAnalysisAPISmoke(IntegrationTestCase):
	def test_autocomplete_suggestions_shape(self) -> None:
		out = get_suggestions()
		self.assertIsInstance(out, dict)
		self.assertIn("research_source", out)
		self.assertIn("research_content", out)
		self.assertIn("content_analysis", out)
		rs = out["research_source"]
		self.assertIsInstance(rs, dict)
		for key in ("source_type", "country", "city", "ownership"):
			self.assertIn(key, rs)
			self.assertIsInstance(rs[key], list)
		rc = out["research_content"]
		self.assertIn("title", rc)
		self.assertIsInstance(rc["title"], list)
		ca = out["content_analysis"]
		for key in (
			"classification",
			"list_coordinates",
			"list_names_people",
			"list_names_places",
			"list_sides",
		):
			self.assertIn(key, ca)
			self.assertIsInstance(ca[key], list)

	def test_research_network_shape(self) -> None:
		out = get_research_network(limit=50, depth=1)
		self.assertIsInstance(out, dict)
		self.assertIn("nodes", out)
		self.assertIn("edges", out)
		self.assertIsInstance(out["nodes"], list)
		self.assertIsInstance(out["edges"], list)

	def test_research_network_invalid_center_still_valid_payload(self) -> None:
		out = get_research_network(center_content="nonexistent-content-xyz", limit=80, depth=2)
		self.assertIsInstance(out["nodes"], list)
		self.assertIsInstance(out["edges"], list)

	def test_research_network_clamps_extreme_params(self) -> None:
		# limit / depth are clamped server-side; must not error
		out = get_research_network(limit=99999, depth=50)
		self.assertIsInstance(out["nodes"], list)
		self.assertIsInstance(out["edges"], list)

	def test_timeline_returns_bounded_list(self) -> None:
		out = get_timeline_events(limit=20)
		self.assertIsInstance(out, list)
		self.assertLessEqual(len(out), 20)
		for row in out:
			self.assertIn("record_type", row)
			self.assertIn("timeline_date", row)
			self.assertIn("primary_doctype", row)
			self.assertIn("primary_name", row)
			self.assertIn(row["record_type"], ("source", "content", "analysis"))

	def test_timeline_clamps_oversized_limit(self) -> None:
		out = get_timeline_events(limit=5000)
		self.assertIsInstance(out, list)
		self.assertLessEqual(len(out), 1000)

	def test_timeline_record_type_filter(self) -> None:
		out = get_timeline_events(limit=50, record_types="source")
		self.assertIsInstance(out, list)
		for row in out:
			self.assertEqual(row["record_type"], "source")

	def test_timeline_search_unlikely_string(self) -> None:
		out = get_timeline_events(limit=100, search="___nonexistent_token_xyz___")
		self.assertIsInstance(out, list)
		self.assertEqual(len(out), 0)

	def test_timeline_page_contract(self) -> None:
		out = get_timeline_events_page(page_size=15, fetch_window=400)
		self.assertIsInstance(out, dict)
		self.assertIn("events", out)
		self.assertIn("next_cursor", out)
		self.assertIn("has_more", out)
		self.assertIn("fetched_total", out)
		self.assertIn("offset", out)
		self.assertIsInstance(out["events"], list)
		self.assertLessEqual(len(out["events"]), 15)

	def test_research_network_respects_no_cache(self) -> None:
		a = get_research_network(limit=40, depth=1, no_cache=1)
		b = get_research_network(limit=40, depth=1, no_cache=1)
		self.assertIsInstance(a.get("nodes"), list)
		self.assertIsInstance(b.get("nodes"), list)

	def test_site_scale_snapshot_shape(self) -> None:
		out = get_site_scale_snapshot()
		self.assertIsInstance(out, dict)
		for key in (
			"research_sources",
			"research_contents",
			"content_analysis_rows",
			"content_relations",
			"orphan_analysis_rows",
		):
			self.assertIn(key, out)
			self.assertIsInstance(out[key], int)
