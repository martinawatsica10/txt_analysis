# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Strings that appear in workspace / dashboard JSON or SQL but must be in translation catalogs.

`bench get-untranslated` only collects `_()` from code; this module lists matching English keys so
translators can fill `translations/*.csv`. The function is never called at runtime.
"""

from __future__ import annotations

from frappe import _


def _txt_analysis_translation_keys() -> tuple[str, ...]:
	return (
		# Summary report SQL metric names (translated at runtime via _(row[0]))
		_("Total Sources"),
		_("Total Contents"),
		_("Total Analysis Rows"),
		_("Avg Source Importance"),
		_("Avg Content Importance"),
		_("Sources With Content"),
		_("Contents With Analysis"),
		# Workspace & number cards (labels in JSON)
		_("Analytics"),
		_("Quick access: lists, pipeline, dashboards & reports"),
		_("Recent activity"),
		_("Recent Research Content"),
		_("More reports & tools (sidebar)"),
		_("Research Sources"),
		_("Research Contents"),
		_("Content Analysis Rows"),
		_("Content over time"),
		_("Sources by type"),
		_("Analysis by classification"),
		_("New Research Content"),
		_("Content pipeline"),
		_("Sources dashboard"),
		_("TA Overview Dashboard"),
		_("Summary Metrics"),
		_("Full library export"),
		_("Analysis coverage"),
		_("Missing analysis"),
		_("Data Import"),
		_("Data Export"),
		_("File"),
		_("Print Format"),
		# Dashboard & number card Doc names (shown in UI)
		_("TA Research Overview"),
		_("TA Research Content Trend"),
		_("TA Source Types Distribution"),
		_("TA Countries Overview"),
		_("TA Classification Overview"),
		_("TA Research Sources Count"),
		_("TA Research Contents Count"),
		_("TA Content Analysis Count"),
		_("TA Sum Source Importance"),
		# Kanban (column titles match Select options; translate for display)
		_("TA Research Content Pipeline"),
		# Workspace sidebar shortcuts (labels must match Workspace Link rows)
		_("All contents + sources"),
		_("Cross-content links"),
		_("Data quality"),
		_("Entity rollup"),
		_("Monthly activity"),
		_("Pipeline overview"),
		_("Recent contents"),
		_("Research calendar"),
		_("Pipeline metric (average)"),
		_("Source importance (sum)"),
		_("Sum of source importance"),
		_("Home"),
		_("Report"),
		_("More reports &amp; tools (sidebar)"),
		_("Quick access: lists, pipeline, dashboards &amp; reports"),
		# Workspace / sidebar sections (menu reorganization)
		_("Txt Analysis"),
		_("Overview"),
		_("Research library"),
		_("Pipeline & views"),
		_("Pipeline & calendar"),
		_("Dashboards"),
		_("Maps & timeline"),
		_("Key reports"),
		_("All reports & tools"),
		_("Reports"),
		_("Data tools"),
		_("Analysis & relations"),
		_("Source intelligence"),
		_("Exports & flat data"),
		_("Activity & quality"),
		_("Relationship map"),
		_("Activity timeline"),
		_("Txt Analysis: Workspace home"),
	)
