// Copyright (c) 2026, Txt Analysis and contributors
// Desk navigation constants (keep in sync with txt_analysis/config/desk.py).

frappe.provide("txt_analysis.config");

Object.assign(txt_analysis.config, {
	WORKSPACE_NAME: "Txt Analysis",
	WORKSPACE_LABEL: "Txt Analysis",
	WORKSPACE_ROUTE: "txt-analysis",
	LEGACY_WORKSPACE_ROUTE: "txt-analysis-home",
	APP_HOME: "/app/txt-analysis",
	KANBAN_BOARD_NAME: "TA Research Content Pipeline",
	OVERVIEW_DASHBOARD_NAME: "TA Research Overview",
});

$(document).on("startup", function () {
	frappe.provide("frappe.re_route");
	if (txt_analysis.config.LEGACY_WORKSPACE_ROUTE !== txt_analysis.config.WORKSPACE_ROUTE) {
		frappe.re_route[txt_analysis.config.LEGACY_WORKSPACE_ROUTE] =
			txt_analysis.config.WORKSPACE_ROUTE;
	}
});
