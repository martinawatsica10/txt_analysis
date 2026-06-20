frappe.listview_settings["Research Source"] = {
	add_fields: ["source_type", "country", "city", "importance"],
	onload(listview) {
		txt_analysis.list.add_toolbar_buttons(listview);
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
