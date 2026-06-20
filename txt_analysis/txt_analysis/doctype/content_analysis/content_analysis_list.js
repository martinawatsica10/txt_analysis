frappe.listview_settings["Content Analysis"] = {
	add_fields: ["content", "classification", "date_analysis"],
	onload(listview) {
		txt_analysis.list.add_toolbar_buttons(listview);
	},
	get_indicator(doc) {
		const c = (doc.classification || "").trim();
		if (c) {
			return [c.slice(0, 40), "purple"];
		}
		return [__("Analysis"), "gray"];
	},
};
