// Copyright (c) 2026, Txt Analysis and contributors
// Desk shortcuts for Txt Analysis (global when not typing in inputs).
// Pass translated strings from __() at each call site so translation extractors collect keys.

frappe.provide("txt_analysis.desk_shortcuts");

$(document).on("startup", function () {
	if (!frappe.ui?.keys || frappe.session.user === "Guest") {
		return;
	}

	const reg = (shortcut, route_parts, description) => {
		frappe.ui.keys.add_shortcut({
			shortcut,
			action: () => {
				frappe.set_route.apply(null, route_parts);
			},
			description,
			ignore_inputs: true,
		});
	};

	reg("alt+shift+1", ["List", "Research Source"], __("Txt Analysis: Research Sources"));
	reg("alt+shift+2", ["List", "Research Content"], __("Txt Analysis: Research Contents"));
	reg("alt+shift+3", ["List", "Content Analysis"], __("Txt Analysis: Content Analysis"));
	reg(
		"alt+shift+d",
		["dashboard-view", "TA Research Overview"],
		__("Txt Analysis: Overview dashboard")
	);
	reg(
		"alt+shift+k",
		["List", "Research Content", "Kanban", "TA Research Content Pipeline"],
		__("Txt Analysis: Content Kanban")
	);
	reg(
		"alt+shift+n",
		["Form", "Research Content", "new"],
		__("Txt Analysis: New Research Content")
	);
	reg(
		"alt+shift+s",
		["List", "Research Source", "Dashboard"],
		__("Txt Analysis: Research Source dashboard view")
	);
	reg(
		"alt+shift+m",
		["query-report", "TA Summary Metrics"],
		__("Txt Analysis: Summary metrics report")
	);
	reg(
		"alt+shift+r",
		["query-report", "TA Research Full Data"],
		__("Txt Analysis: Full data report")
	);
	reg(
		"alt+shift+c",
		["query-report", "TA Analysis Coverage"],
		__("Txt Analysis: Analysis coverage report")
	);
});
