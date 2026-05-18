// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.ui.form.on("Content Analysis", {
	refresh(frm) {
		txt_analysis.autocomplete.load_and_bind(frm, [
			{
				bucket: "content_analysis",
				field: "classification",
				frm_field: "classification",
				mode: "line",
			},
			{
				bucket: "content_analysis",
				field: "list_coordinates",
				frm_field: "list_coordinates",
				mode: "line",
			},
			{
				bucket: "content_analysis",
				field: "list_names_people",
				frm_field: "list_names_people",
				mode: "token",
			},
			{
				bucket: "content_analysis",
				field: "list_names_places",
				frm_field: "list_names_places",
				mode: "token",
			},
			{
				bucket: "content_analysis",
				field: "list_sides",
				frm_field: "list_sides",
				mode: "token",
			},
		]);
		if (!frm.is_new()) {
			frm.add_custom_button(
				__("Attachment folder"),
				() => txt_analysis.open_record_attachment_folder(frm),
				__("Txt Analysis")
			);
		}
		if (frm.is_new() || !frm.doc.content) {
			return;
		}
		frm.add_custom_button(
			__("Open research content"),
			() => frappe.set_route("Form", "Research Content", frm.doc.content),
			__("Txt Analysis")
		);

		const fg = __("Print & email");
		frm.add_custom_button(__("Print"), () => frm.print_doc(), fg);
		frm.add_custom_button(__("Email"), () => frm.email_doc(), fg);
		if (frm.meta.allow_copy) {
			frm.add_custom_button(__("Duplicate"), () => frm.copy_doc(), fg);
		}
	},
});
