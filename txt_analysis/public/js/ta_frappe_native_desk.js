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
