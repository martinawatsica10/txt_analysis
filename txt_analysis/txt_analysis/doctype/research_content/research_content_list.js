frappe.listview_settings["Research Content"] = {
	add_fields: ["source", "content_status", "importance", "date_content"],
	onload(listview) {
		txt_analysis.list.add_toolbar_buttons(listview);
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
