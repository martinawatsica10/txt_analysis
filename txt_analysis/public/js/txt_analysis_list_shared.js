// Copyright (c) 2026, Txt Analysis and contributors
// Shared list view toolbar actions (loaded via hooks.py doctype_list_js).

frappe.provide("txt_analysis.list");

txt_analysis.list.add_toolbar_buttons = function (listview) {
	const workspace =
		(txt_analysis.config && txt_analysis.config.WORKSPACE_NAME) || "Txt Analysis";
	listview.page.add_inner_button(
		__("Txt Analysis"),
		function () {
			frappe.set_route("Workspaces", workspace);
		},
		__("Frappe")
	);
	listview.page.add_inner_button(
		__("Data export"),
		function () {
			frappe.set_route("Form", "Data Export");
		},
		__("Frappe")
	);
};
