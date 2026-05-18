# Txt Analysis

## Requirements

- [Frappe Framework](https://github.com/frappe/frappe) (same major version as your bench; this app follows the framework Python requirement, e.g. Python 3.14 with Frappe v16-style benches).
- [Bench](https://github.com/frappe/bench) for installation and deployment.

## Installation

From your bench directory:

```bash
bench get-app <git-url> --branch <branch>
bench --site <site> install-app txt_analysis
bench --site gi.frap migrate
bench build --app txt_analysis
```

After `migrate`, the app re-imports the standard **Workspace** and **TA Research Overview** dashboard so shipped layouts stay recoverable. A **TA Research Content Pipeline** Kanban is created when missing (based on `content_status` on Research Content).

## Features

### DocTypes

| DocType | Purpose |
|--------|---------|
| **Research Source** | Catalogued information sources (type, geography, importance, links). |
| **Research Content** | Primary research items (body, pipeline status, attachments, cross-references). |
| **Content Analysis** | Analysis classifications and extracted entities, linked to content. |
| **Research Content Relation** | Child table for linking related contents (drives the relationship map). |

### Desk

- Workspace **Txt Analysis** with shortcuts, number cards, dashboard charts, and report links (including calendar, recent/monthly reports, data quality, and flat exports).
- Pages: **Activity timeline** (server-side filters, search, date range, CSV export) and **Research relationship map** (graph budget, layer toggles, JSON/CSV export).
- **Research Content** calendar view and **Kanban** by pipeline status.
- Form toolbar actions (**Txt Analysis** menu): open relationship map / timeline from **Research Content**, filtered content list from **Research Source**, jump to parent content from **Content Analysis**.
- List view helpers (**Frappe** button group + colored indicators via `ta_frappe_native_desk.js`): quick jump to this workspace, **Data Export** form, pipeline/importance badges on lists.

### Frappe framework (native print, export, collaboration)

Txt Analysis is a normal Frappe app: you keep the full desk feature set.

| Area | What you get |
|------|----------------|
| **List** | Standard filters, save filters, sort, bulk actions, **Menu → Export**, print, tags, assignment. |
| **Form** | Attachments, comments, **Share**, **Assign**, connections, **Track changes** history, awesomebar / links. |
| **Print / PDF** | **Research Content** defaults to print format **TA Research Content Summary** (Jinja; re-imported on migrate). Forms also expose **Print & email** (uses `print_doc` / `email_doc`). Add more formats under **Print Format**. |
| **Import / export** | **Data Import** and **Data Export** in the workspace sidebar; **Data export** on lists opens the core export dialog (pick DocType, fields, filters, Excel/CSV). |
| **Reports** | Script/query reports use the standard report UI (filters, export, charts, print where enabled). |
| **Duplicate** | `allow_copy` is on **Research Source**, **Research Content**, and **Content Analysis** (menu or **Duplicate** in **Print & email** on the form). |

### Reports

- **Script reports** (Python `execute`) for metrics, exports, and legacy desktop parity; see `txt_analysis/txt_analysis/report/report_registry.py` and `LEGACY_DESKTOP_PARITY.md`.
- **Query report**: **TA SQL Sources Snapshot** (flat source rows).

### APIs (whitelisted)

- `txt_analysis.api.timeline.get_timeline_events` — chronological activity (permission-aware; bounded fetch per DocType).
- `txt_analysis.api.timeline.get_timeline_events_page` — same filters with **offset cursor** pagination (`events`, `next_cursor`, `has_more`, `fetched_total`, `offset`; optional `fetch_window` caps DB merge size) for large sites.
- `txt_analysis.api.graph.get_research_network` — graph nodes/edges for the map (only content visible to the user; relations require both endpoints visible). Short **per-user cache** (~75s); pass `no_cache=1` to refresh after edits.
- `txt_analysis.api.autocomplete.get_suggestions` — distinct values for form fields.
- `txt_analysis.api.scale_metrics.get_site_scale_snapshot` — cached table counts + orphan analysis rows (warmed by the daily scheduler).

### Operations

- Daily scheduler job logs orphan **Content Analysis** rows and refreshes the **site scale** cache used by `get_site_scale_snapshot` (see `txt_analysis/tasks.py` and `txt_analysis/utils/site_scale.py`).

## Module layout (Frappe conventions)

Shipped artifacts live under the **Txt Analysis** module package `txt_analysis/txt_analysis/txt_analysis/`, mirroring core apps (`frappe`, `erpnext`, etc.):

| Kind | Typical files on disk |
|------|------------------------|
| **DocType** | `doctype/<scrub>/<scrub>.json`, `<scrub>.py`, `test_<scrub>.py`, optional `<scrub>.js` (form), `<scrub>_list.js`, `<scrub>_dashboard.py`, … |
| **Report** | `report/<scrub>/<scrub>.json` plus `*.py` for Script Report (`execute`) or SQL in JSON for Query Report; optional `<scrub>.js` for `frappe.query_reports[...]`. |
| **Page** | `page/<page_name>/<page_name>.json`, `.js`, optional `.py` (`get_context`), optional `.html` / `.css`. |
| **Print format, Dashboard, Workspace, …** | Same pattern: JSON under the module tree; Python only when the DocType or page needs it. |

Frappe merges **module** `doctype/*.js` into form meta automatically (`FormMeta.add_code`); this app no longer duplicates those scripts via `hooks.py` `doctype_js`. Shared desk-only assets stay under `txt_analysis/public/` (e.g. `app_include_js`, `page_js`).

## Development

```bash
cd apps/txt_analysis
pre-commit install
```

### Tests

```bash
bench --site <site> set-config allow_tests true
bench --site <site> run-tests --app txt_analysis
```

Tests cover script reports (`test_report_smoke`), all registered query reports (`test_query_report_smoke`), consolidated API smoke tests (`test_api_smoke`), and selected DocType validation.

## CI

GitHub Actions workflows run tests and linters on push/PR (see `.github/workflows/`).

## License

MIT
