// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.provide("txt_analysis");

/** Open core File Manager at the per-record folder under Home/Attachments/Txt Analysis/… */
txt_analysis.open_record_attachment_folder = function (frm) {
	if (!frm || frm.is_new()) {
		return;
	}
	frappe.call({
		method: "txt_analysis.api.file_folders.get_record_attachment_folder_route",
		args: { doctype: frm.doctype, name: frm.doc.name },
		freeze: true,
		freeze_message: __("Opening File Manager…"),
		callback(r) {
			if (r.message && Array.isArray(r.message.route)) {
				frappe.set_route(...r.message.route);
			}
		},
	});
};

// Native Frappe desk integration: list indicators and quick routes to core tools (workspace, Data Export).

$(document).on("startup", function () {
	const workspace_route = () => frappe.set_route("Workspaces", "Txt Analysis");
	const data_export_route = () => frappe.set_route("Form", "Data Export");

	frappe.listview_settings["Research Content"] = {
		add_fields: ["source", "content_status", "importance", "date_content"],
		onload(listview) {
			listview.page.add_inner_button(__("Txt Analysis home"), workspace_route, __("Frappe"));
			listview.page.add_inner_button(__("Data export"), data_export_route, __("Frappe"));
		},
		get_indicator(doc) {
			const st = doc.content_status || "";
			if (!st) {
				return [__("No status"), "gray"];
			}
			const colors = {
				Capture: "gray",
				Triage: "blue",
				"In Analysis": "orange",
				Published: "green",
				Archived: "darkgrey",
			};
			const color = colors[st] || "gray";
			return [st, color, "content_status,=," + st];
		},
	};

	frappe.listview_settings["Research Source"] = {
		add_fields: ["source_type", "country", "city", "importance"],
		onload(listview) {
			listview.page.add_inner_button(__("Txt Analysis home"), workspace_route, __("Frappe"));
			listview.page.add_inner_button(__("Data export"), data_export_route, __("Frappe"));
		},
		get_indicator(doc) {
			const imp = flt(doc.importance);
			if (imp >= 7) {
				return [__("High importance"), "red", "importance,>=,7"];
			}
			if (imp >= 4) {
				return [__("Medium importance"), "orange", "importance,>=,4"];
			}
			return [__("Source"), "blue"];
		},
	};

	frappe.listview_settings["Content Analysis"] = {
		add_fields: ["content", "classification", "date_analysis"],
		onload(listview) {
			listview.page.add_inner_button(__("Txt Analysis home"), workspace_route, __("Frappe"));
			listview.page.add_inner_button(__("Data export"), data_export_route, __("Frappe"));
		},
		get_indicator(doc) {
			const c = (doc.classification || "").trim();
			if (c) {
				return [c.slice(0, 40), "purple"];
			}
			return [__("Analysis"), "gray"];
		},
	};
});
