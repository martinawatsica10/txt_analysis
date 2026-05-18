// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.ui.form.on("Research Source", {
	refresh(frm) {
		txt_analysis.autocomplete.load_and_bind(frm, [
			{
				bucket: "research_source",
				field: "source_type",
				frm_field: "source_type",
				mode: "line",
			},
			{ bucket: "research_source", field: "country", frm_field: "country", mode: "line" },
			{ bucket: "research_source", field: "city", frm_field: "city", mode: "line" },
			{
				bucket: "research_source",
				field: "ownership",
				frm_field: "ownership",
				mode: "line",
			},
		]);
		if (frm.is_new()) {
			return;
		}
		frm.add_custom_button(
			__("Research contents"),
			() => {
				frappe.route_options = { source: frm.doc.name };
				frappe.set_route("List", "Research Content");
			},
			__("Txt Analysis")
		);
		frm.add_custom_button(
			__("Attachment folder"),
			() => txt_analysis.open_record_attachment_folder(frm),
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
