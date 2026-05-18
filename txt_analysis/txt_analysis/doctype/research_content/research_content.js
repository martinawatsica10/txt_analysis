// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.ui.form.on("Research Content", {
	refresh(frm) {
		txt_analysis.autocomplete.load_and_bind(frm, [
			{ bucket: "research_content", field: "title", frm_field: "title", mode: "line" },
		]);
		if (frm.is_new()) {
			return;
		}
		frm.add_custom_button(
			__("Relationship map"),
			() => {
				sessionStorage.setItem("ta_network_center", frm.doc.name);
				frappe.set_route("research-network");
			},
			__("Txt Analysis")
		);
		frm.add_custom_button(
			__("Activity timeline"),
			() => frappe.set_route("research-timeline"),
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
