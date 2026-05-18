# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Registry of Script/Query reports for smoke tests and legacy desktop parity checks.

Legacy templates are defined in ``widgets/reports_tab.py`` of the Text Analysis Manager
desktop project (``/home/frappe/Downloads/txt_analysis``).
"""

from __future__ import annotations

# (Frappe Report name, dotted path to Python module containing ``execute``)
# Query Reports (not executed by ``test_report_smoke`` — no Python ``execute`` module).
# Covered by ``txt_analysis.tests.test_query_report_smoke``.
QUERY_REPORT_NAMES: tuple[str, ...] = ("TA SQL Sources Snapshot",)

SCRIPT_REPORT_MODULES: tuple[tuple[str, str], ...] = (
	("TA Summary Metrics", "txt_analysis.txt_analysis.report.ta_summary_metrics.ta_summary_metrics"),
	("TA Research Full Data", "txt_analysis.txt_analysis.report.ta_research_full_data.ta_research_full_data"),
	(
		"TA Content Without Analysis",
		"txt_analysis.txt_analysis.report.ta_content_without_analysis.ta_content_without_analysis",
	),
	(
		"TA Top Sources By Importance",
		"txt_analysis.txt_analysis.report.ta_top_sources_by_importance.ta_top_sources_by_importance",
	),
	("TA Content By Source", "txt_analysis.txt_analysis.report.ta_content_by_source.ta_content_by_source"),
	("TA Sources By Type", "txt_analysis.txt_analysis.report.ta_sources_by_type.ta_sources_by_type"),
	("TA Sources By Country", "txt_analysis.txt_analysis.report.ta_sources_by_country.ta_sources_by_country"),
	(
		"TA Geographic Distribution",
		"txt_analysis.txt_analysis.report.ta_geographic_distribution.ta_geographic_distribution",
	),
	(
		"TA Classification Distribution",
		"txt_analysis.txt_analysis.report.ta_classification_distribution.ta_classification_distribution",
	),
	("TA Analysis Coverage", "txt_analysis.txt_analysis.report.ta_analysis_coverage.ta_analysis_coverage"),
	(
		"TA Cross Content Relations",
		"txt_analysis.txt_analysis.report.ta_cross_content_relations.ta_cross_content_relations",
	),
	("TA Entity Rollup", "txt_analysis.txt_analysis.report.ta_entity_rollup.ta_entity_rollup"),
	("TA Pipeline Overview", "txt_analysis.txt_analysis.report.ta_pipeline_overview.ta_pipeline_overview"),
	(
		"TA All Contents With Sources",
		"txt_analysis.txt_analysis.report.ta_all_contents_with_sources.ta_all_contents_with_sources",
	),
	("TA All Analysis Flat", "txt_analysis.txt_analysis.report.ta_all_analysis_flat.ta_all_analysis_flat"),
	("TA Monthly Activity", "txt_analysis.txt_analysis.report.ta_monthly_activity.ta_monthly_activity"),
	("TA Recent Contents", "txt_analysis.txt_analysis.report.ta_recent_contents.ta_recent_contents"),
	(
		"TA Recent Additions 7 Days",
		"txt_analysis.txt_analysis.report.ta_recent_additions_7d.ta_recent_additions_7d",
	),
	(
		"TA Sources Without Content",
		"txt_analysis.txt_analysis.report.ta_sources_without_content.ta_sources_without_content",
	),
	(
		"TA Contents With Analysis",
		"txt_analysis.txt_analysis.report.ta_contents_with_analysis.ta_contents_with_analysis",
	),
	(
		"TA Most Analyzed Contents",
		"txt_analysis.txt_analysis.report.ta_most_analyzed_contents.ta_most_analyzed_contents",
	),
	(
		"TA Most Active Sources",
		"txt_analysis.txt_analysis.report.ta_most_active_sources.ta_most_active_sources",
	),
	(
		"TA Source Type Avg Importance",
		"txt_analysis.txt_analysis.report.ta_source_type_avg_importance.ta_source_type_avg_importance",
	),
	(
		"TA Source Importance Bands",
		"txt_analysis.txt_analysis.report.ta_source_importance_bands.ta_source_importance_bands",
	),
	(
		"TA Content Importance Bands",
		"txt_analysis.txt_analysis.report.ta_content_importance_bands.ta_content_importance_bands",
	),
	(
		"TA Avg Importance By Country",
		"txt_analysis.txt_analysis.report.ta_avg_importance_by_country.ta_avg_importance_by_country",
	),
	(
		"TA Avg Importance By City",
		"txt_analysis.txt_analysis.report.ta_avg_importance_by_city.ta_avg_importance_by_city",
	),
	(
		"TA Avg Content Importance By Source",
		"txt_analysis.txt_analysis.report.ta_avg_content_importance_by_source.ta_avg_content_importance_by_source",
	),
	("TA Sources By City", "txt_analysis.txt_analysis.report.ta_sources_by_city.ta_sources_by_city"),
	(
		"TA Content Rows By Country",
		"txt_analysis.txt_analysis.report.ta_content_rows_by_country.ta_content_rows_by_country",
	),
	("TA Source Statistics", "txt_analysis.txt_analysis.report.ta_source_statistics.ta_source_statistics"),
	(
		"TA Content Stats By Source Type",
		"txt_analysis.txt_analysis.report.ta_content_stats_by_source_type.ta_content_stats_by_source_type",
	),
	(
		"TA People Field Groups Legacy",
		"txt_analysis.txt_analysis.report.ta_people_field_groups_legacy.ta_people_field_groups_legacy",
	),
	(
		"TA Places Field Groups Legacy",
		"txt_analysis.txt_analysis.report.ta_places_field_groups_legacy.ta_places_field_groups_legacy",
	),
	(
		"TA Data Quality Metrics",
		"txt_analysis.txt_analysis.report.ta_data_quality_metrics.ta_data_quality_metrics",
	),
)

# translation_key from desktop ``template_definitions`` → Frappe Report name (or notes)
LEGACY_TEMPLATE_MAP: dict[str, str] = {
	"report_all_sources": "TA SQL Sources Snapshot (Query Report) — flat source rows",
	"report_all_contents": "TA All Contents With Sources",
	"report_all_analysis": "TA All Analysis Flat",
	"report_sources_by_type": "TA Sources By Type",
	"report_sources_by_country": "TA Sources By Country",
	"report_content_count": "TA Content By Source",
	"report_importance_avg": "TA Source Type Avg Importance",
	"report_full_join": "TA Research Full Data",
	"report_recent_content": "TA Recent Contents (default 30 days; matches datetime filter intent)",
	"report_content_by_month": "TA Monthly Activity → Research Content",
	"report_sources_by_date": "TA Monthly Activity → Research Source",
	"report_analysis_trends": "TA Monthly Activity → Content Analysis",
	"report_top_sources_importance": "TA Top Sources By Importance",
	"report_importance_distribution": "TA Source Importance Bands",
	"report_avg_importance_country": "TA Avg Importance By Country",
	"report_avg_importance_city": "TA Avg Importance By City",
	"report_content_importance_stats": "TA Avg Content Importance By Source",
	"report_sources_by_city": "TA Sources By City",
	"report_content_by_country": "TA Content Rows By Country",
	"report_geographic_distribution": "TA Geographic Distribution",
	"report_content_with_analysis": "TA Contents With Analysis",
	"report_content_without_analysis": "TA Content Without Analysis",
	"report_classification_distribution": "TA Classification Distribution",
	"report_content_by_importance": "TA Content Importance Bands",
	"report_most_analyzed_content": "TA Most Analyzed Contents",
	"report_most_active_sources": "TA Most Active Sources",
	"report_sources_without_content": "TA Sources Without Content",
	"report_analysis_coverage": "TA Analysis Coverage",
	"report_recent_additions": "TA Recent Additions 7 Days",
	"report_source_statistics": "TA Source Statistics",
	"report_content_stats_by_type": "TA Content Stats By Source Type",
	"report_people_mentioned": "TA People Field Groups Legacy (full-cell GROUP BY, same as desktop SQL)",
	"report_places_mentioned": "TA Places Field Groups Legacy",
	"report_data_quality_metrics": "TA Data Quality Metrics (attachments → Research Content.attachment)",
	"report_comprehensive_overview": "TA Summary Metrics",
}


def run_script_report_smoke(execute_fn, filters: dict | None = None) -> None:
	"""Call ``execute`` and consume the return tuple without asserting on data."""
	out = execute_fn(filters or {})
	if not isinstance(out, tuple) or len(out) < 2:
		raise ValueError("execute() must return a tuple with at least (columns, data)")
	columns, data = out[0], out[1]
	if not isinstance(columns, list) or not isinstance(data, list):
		raise TypeError("columns and data must be lists")
