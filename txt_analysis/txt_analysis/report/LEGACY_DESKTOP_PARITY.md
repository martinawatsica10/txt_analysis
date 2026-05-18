# Desktop Text Analysis Manager → Txt Analysis (Frappe) report parity

This maps **SQL quick templates** from the legacy PyQt project (`widgets/reports_tab.py` in `/home/frappe/Downloads/txt_analysis`) to **Frappe Report** documents in `txt_analysis`.

## Schema translation (SQLite → Frappe)

| Desktop table / column | Frappe |
|------------------------|--------|
| `sources` | `tabResearch Source` (`type` → `source_type`, `name` → doc name via `source_name` + autoname) |
| `contents` | `tabResearch Content` (`sources_id` → `source` Link) |
| `content_analysis` | `tabContent Analysis` (`content_id` → `content` Link) |
| `date_creation` | `creation` (standard column on all DocTypes) |
| `attachments` (pipe paths) | `attachment` (single **Attach**) + **File** children; data-quality metric uses `attachment` |

## Template → Frappe report

| Desktop `template_definitions` key | Frappe report |
|-----------------------------------|---------------|
| `report_all_sources` | **TA SQL Sources Snapshot** (Query Report) |
| `report_all_contents` | **TA All Contents With Sources** |
| `report_all_analysis` | **TA All Analysis Flat** |
| `report_sources_by_type` | **TA Sources By Type** |
| `report_sources_by_country` | **TA Sources By Country** |
| `report_content_count` | **TA Content By Source** |
| `report_importance_avg` | **TA Source Type Avg Importance** |
| `report_full_join` | **TA Research Full Data** (curated columns; not `SELECT *`) |
| `report_recent_content` | **TA Recent Contents** (`DATE_SUB` vs SQLite `datetime('now', '-30 days')`) |
| `report_content_by_month` | **TA Monthly Activity** → document = Research Content |
| `report_sources_by_date` | **TA Monthly Activity** → Research Source |
| `report_analysis_trends` | **TA Monthly Activity** → Content Analysis (`COALESCE(date_analysis, creation)`) |
| `report_top_sources_importance` | **TA Top Sources By Importance** (limit configurable; desktop used 20) |
| `report_importance_distribution` | **TA Source Importance Bands** |
| `report_avg_importance_country` | **TA Avg Importance By Country** |
| `report_avg_importance_city` | **TA Avg Importance By City** |
| `report_content_importance_stats` | **TA Avg Content Importance By Source** |
| `report_sources_by_city` | **TA Sources By City** |
| `report_content_by_country` | **TA Content Rows By Country** |
| `report_geographic_distribution` | **TA Geographic Distribution** |
| `report_content_with_analysis` | **TA Contents With Analysis** |
| `report_content_without_analysis` | **TA Content Without Analysis** |
| `report_classification_distribution` | **TA Classification Distribution** |
| `report_content_by_importance` | **TA Content Importance Bands** |
| `report_most_analyzed_content` | **TA Most Analyzed Contents** |
| `report_most_active_sources` | **TA Most Active Sources** |
| `report_sources_without_content` | **TA Sources Without Content** |
| `report_analysis_coverage` | **TA Analysis Coverage** |
| `report_recent_additions` | **TA Recent Additions 7 Days** (default 7 days; configurable) |
| `report_source_statistics` | **TA Source Statistics** |
| `report_content_stats_by_type` | **TA Content Stats By Source Type** |
| `report_people_mentioned` | **TA People Field Groups Legacy** (same SQL semantics: `GROUP BY` whole field) |
| `report_places_mentioned` | **TA Places Field Groups Legacy** |
| `report_data_quality_metrics` | **TA Data Quality Metrics** |
| `report_comprehensive_overview` | **TA Summary Metrics** |

## Semantic differences (by design)

- **People / places “mentions”**: Desktop **`TA People Field Groups Legacy`** groups the **entire** `list_names_people` cell (comma-separated lists stay one bucket). **TA Entity Rollup** tokenizes on `,;\\n` like desk autocomplete—better for analytics, different numbers.
- **Full join**: Desktop `SELECT s.*, c.*, ca.*`; Frappe **TA Research Full Data** exposes a fixed, analyst-friendly column set with previews and Links.
- **Charts**: Desktop toggles chart types in the UI; Frappe Script Reports return optional **frappe-charts** payloads (`bar` / `pie` / `donut` / etc.) per report.

## Verification

1. `bench migrate` after pulling report JSON.
2. Run automated smoke tests:  
   `bench --site <site> run-tests --app txt_analysis --module txt_analysis.tests.test_report_smoke`
3. Manually open a few high-value reports in Desk and confirm row shapes against a known site.

Registry: `report_registry.py` (`SCRIPT_REPORT_MODULES`, `LEGACY_TEMPLATE_MAP`).
