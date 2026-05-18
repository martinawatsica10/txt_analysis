// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.views.calendar["Research Content"] = {
	field_map: {
		start: "date_content",
		end: "date_content",
		id: "name",
		title: "title",
		allDay: 0,
	},
	get_css_class: function (data) {
		const s = (data.content_status || "").toLowerCase().replace(/\s+/g, "-");
		return s ? "ta-cal-" + s : "";
	},
	options: {
		header: {
			left: "prev,next today",
			center: "title",
			right: "month,agendaWeek,agendaDay",
		},
	},
};
