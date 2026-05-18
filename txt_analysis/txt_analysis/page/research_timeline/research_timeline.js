// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.pages["research-timeline"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Activity timeline"),
		single_column: true,
	});

	page.set_secondary_action(__("Refresh"), () => load_timeline(true));

	page.add_inner_button(__("Export CSV"), () => export_csv());

	let load_more_btn = null;

	const filter_field = page.add_field({
		fieldname: "record_filter",
		fieldtype: "Select",
		label: __("Record type"),
		options: [
			{ label: __("All"), value: "" },
			{ label: __("Sources"), value: "source" },
			{ label: __("Contents"), value: "content" },
			{ label: __("Analysis"), value: "analysis" },
		],
		default: "",
	});

	const search_field = page.add_field({
		fieldname: "search_text",
		fieldtype: "Data",
		label: __("Search"),
		description: __("Matches label, detail, document name, classification"),
	});

	const limit_field = page.add_field({
		fieldname: "fetch_limit",
		fieldtype: "Select",
		label: __("Max rows"),
		options: ["200", "500", "1000"],
		default: "500",
	});

	const range_field = page.add_field({
		fieldname: "date_range",
		fieldtype: "DateRange",
		label: __("Date range (optional)"),
	});

	$(`<div class="small text-muted mb-3">
		${__(
			"Newest first. Filters run on the server. Large limits use paged loading (Load more). Export includes everything loaded so far."
		)}
	</div>`).appendTo(page.main);

	const list_host = $(`<div class="ta-timeline-list"></div>`);
	list_host.appendTo(page.main);

	const more_row = $(`<div class="mt-2 d-flex align-items-center"></div>`);
	more_row.appendTo(page.main);

	let last_events = [];
	let next_cursor = null;
	let max_rows_cap = 500;

	function type_label(t) {
		if (t === "source") {
			return __("Source");
		}
		if (t === "content") {
			return __("Content");
		}
		if (t === "analysis") {
			return __("Analysis");
		}
		return t;
	}

	function badge_class(t) {
		if (t === "source") {
			return "primary";
		}
		if (t === "content") {
			return "success";
		}
		if (t === "analysis") {
			return "warning";
		}
		return "secondary";
	}

	function render_list(events) {
		list_host.empty();
		if (!events.length) {
			list_host.append(
				`<div class="text-muted">${__("No events match the current filters.")}</div>`
			);
			return;
		}

		const ul = $(`<div class="list-group"></div>`);
		for (const e of events) {
			const when = frappe.datetime.str_to_user(e.timeline_date);
			const item = $(`<a class="list-group-item list-group-item-action"></a>`);
			item.append(
				`<div class="d-flex justify-content-between align-items-center">
					<strong>${frappe.utils.escape_html(e.label || "")}</strong>
					<span class="badge badge-${badge_class(e.record_type)}">${frappe.utils.escape_html(
					type_label(e.record_type)
				)}</span>
				</div>
				<div class="small text-muted">${frappe.utils.escape_html(when)}</div>
				${e.detail ? `<div class="small mt-1">${frappe.utils.escape_html(e.detail)}</div>` : ""}`
			);
			item.on("click", () => {
				frappe.set_route("Form", e.primary_doctype, e.primary_name);
			});
			ul.append(item);
		}
		list_host.append(ul);
	}

	function timeline_filter_args() {
		const rf = filter_field.get_value() || "";
		const dr = range_field.get_value && range_field.get_value();
		let from_date = null;
		let to_date = null;
		if (dr && Array.isArray(dr) && dr.length >= 2) {
			from_date = dr[0] || null;
			to_date = dr[1] || null;
		}
		return {
			record_types: rf || null,
			search: (search_field.get_value() || "").trim() || null,
			from_date,
			to_date,
		};
	}

	function sync_load_more_button() {
		if (!load_more_btn) {
			load_more_btn = $(
				`<button type="button" class="btn btn-default btn-sm">${__("Load more")}</button>`
			);
			load_more_btn.on("click", () => load_more());
			more_row.append(load_more_btn);
		}
		if (next_cursor && last_events.length < max_rows_cap) {
			load_more_btn.show().prop("disabled", false);
		} else {
			load_more_btn.hide();
		}
	}

	function load_timeline(reset) {
		if (reset) {
			next_cursor = null;
			last_events = [];
		}
		max_rows_cap = cint(limit_field.get_value(), 500) || 500;
		const page_size = Math.min(120, max_rows_cap);
		const fetch_window = Math.min(max_rows_cap + 50, 2500);

		frappe.call({
			method: "txt_analysis.api.timeline.get_timeline_events_page",
			args: {
				...timeline_filter_args(),
				page_size,
				fetch_window,
				cursor: next_cursor,
			},
			freeze: Boolean(reset),
			callback: (r) => {
				const msg = r.message || {};
				const chunk = msg.events || [];
				if (reset) {
					last_events = chunk.slice(0, max_rows_cap);
				} else {
					const room = max_rows_cap - last_events.length;
					last_events = last_events.concat(chunk.slice(0, Math.max(0, room)));
				}
				next_cursor =
					msg.has_more && last_events.length < max_rows_cap ? msg.next_cursor : null;
				render_list(last_events);
				sync_load_more_button();
			},
		});
	}

	function load_more() {
		if (!next_cursor || last_events.length >= max_rows_cap) {
			return;
		}
		frappe.call({
			method: "txt_analysis.api.timeline.get_timeline_events_page",
			args: {
				...timeline_filter_args(),
				page_size: Math.min(120, max_rows_cap - last_events.length),
				fetch_window: Math.min(max_rows_cap + 50, 2500),
				cursor: next_cursor,
			},
			freeze: true,
			callback: (r) => {
				const msg = r.message || {};
				const chunk = msg.events || [];
				const room = max_rows_cap - last_events.length;
				last_events = last_events.concat(chunk.slice(0, Math.max(0, room)));
				next_cursor =
					msg.has_more && last_events.length < max_rows_cap ? msg.next_cursor : null;
				render_list(last_events);
				sync_load_more_button();
			},
		});
	}

	function export_csv() {
		if (!last_events.length) {
			frappe.msgprint(__("Nothing to export — adjust filters or refresh."));
			return;
		}
		const headers = ["type", "date", "label", "detail", "doctype", "name", "classification"];
		const lines = [headers.join(",")];
		for (const e of last_events) {
			const row = [
				e.record_type || "",
				e.timeline_date || "",
				e.label || "",
				e.detail || "",
				e.primary_doctype || "",
				e.primary_name || "",
				e.classification || "",
			].map((cell) => {
				const s = String(cell).replace(/"/g, '""');
				return `"${s}"`;
			});
			lines.push(row.join(","));
		}
		const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
		const url = URL.createObjectURL(blob);
		const a = document.createElement("a");
		a.href = url;
		a.download = `ta_activity_timeline_${frappe.datetime.nowdate()}.csv`;
		a.click();
		URL.revokeObjectURL(url);
		frappe.show_alert({ message: __("Exported"), indicator: "green" });
	}

	function bind_filters() {
		const reload = frappe.utils.debounce(() => load_timeline(true), 400);
		if (filter_field.$input) {
			filter_field.$input.on("change", () => load_timeline(true));
		}
		if (limit_field.$input) {
			limit_field.$input.on("change", () => load_timeline(true));
		}
		if (search_field.$input) {
			search_field.$input.on("input", reload);
		}
		if (range_field.$input) {
			range_field.$input.on("change", () => load_timeline(true));
		}
	}

	bind_filters();
	frappe.breadcrumbs.add("Txt Analysis");
	load_timeline(true);
};
