// Copyright (c) 2026, Txt Analysis and contributors
// Work around Frappe desk edge cases affecting Txt Analysis:
// - Chart colors: empty / undefined entries from Dashboard Chart or report chart dialog
// - Script report "Create chart": infer numeric columns from fieldtypes when the first data row is sparse
// - List dashboard view: render_header must not touch filter_area when hide_filters left it unset

// - Donut / percentage charts: skip draw when all values are zero (avoids SVG NaN paths)

$(document).on("startup", function () {
	const PALETTE = ["#2490EF", "#48BB74", "#F5B041", "#935EFF", "#E67E22", "#1ABC9C"];

	function sanitizeColors(colors) {
		if (colors == null) {
			return PALETTE.slice();
		}
		const arr = Array.isArray(colors) ? colors.flat(Infinity) : [colors];
		if (!arr.length) {
			return PALETTE.slice();
		}
		return arr.map((c, i) => {
			const s = c == null ? "" : String(c).trim();
			if (!s || s === "undefined") {
				return PALETTE[i % PALETTE.length];
			}
			return s;
		});
	}

	if (frappe.utils && frappe.utils.make_chart) {
		const _make_chart = frappe.utils.make_chart;
		frappe.utils.make_chart = function (wrapper, custom_options) {
			const opts = custom_options ? { ...custom_options } : {};
			if (opts.colors) {
				opts.colors = sanitizeColors(opts.colors);
			}
			return _make_chart.call(this, wrapper, opts);
		};
	}

	if (frappe.report_utils && frappe.report_utils.make_chart_options) {
		const _mco = frappe.report_utils.make_chart_options;
		frappe.report_utils.make_chart_options = function (columns, raw_data, opts) {
			const o = opts ? { ...opts } : {};
			if (o.colors) {
				o.colors = sanitizeColors(o.colors);
			}
			const out = _mco.call(this, columns, raw_data, o);
			if (out && out.colors) {
				out.colors = sanitizeColors(out.colors);
			}
			return out;
		};
	}

	// Do not replace the Chart constructor (breaks RealtimeChart). Patch makeChartArea only:
	// ResizeObserver can call draw() after the SVG was detached — removeChild then throws.
	if (frappe.Chart && frappe.Chart.prototype && frappe.Chart.prototype.makeChartArea) {
		const _makeChartArea = frappe.Chart.prototype.makeChartArea;
		frappe.Chart.prototype.makeChartArea = function () {
			if (this.svg) {
				const el = this.svg;
				const c = this.container;
				const p = el.parentNode;
				try {
					if (c && p === c && c.contains(el)) {
						c.removeChild(el);
					} else if (p && p.contains(el)) {
						p.removeChild(el);
					}
				} catch (e) {
					/* NotFoundError */
				}
				this.svg = null;
			}
			return _makeChartArea.call(this);
		};
	}

	if (frappe.report_utils && frappe.report_utils.get_field_options_from_report) {
		const _gfs = frappe.report_utils.get_field_options_from_report;
		frappe.report_utils.get_field_options_from_report = function (columns, data) {
			const numeric_types = new Set(["Int", "Float", "Currency", "Percent"]);
			const usable =
				Array.isArray(columns) &&
				columns.length &&
				columns.every((c) => c && c.fieldname && c.fieldtype);
			if (usable) {
				const numeric_fields = columns
					.filter((c) => numeric_types.has(c.fieldtype))
					.map((field) => ({ label: field.label, value: field.fieldname }));
				const non_numeric_fields = columns
					.filter((c) => !numeric_types.has(c.fieldtype))
					.map((field) => ({ label: field.label, value: field.fieldname }));
				return { numeric_fields, non_numeric_fields };
			}
			return _gfs.call(this, columns, data);
		};
	}

	function chart_has_positive_total(data) {
		const datasets = (data && data.datasets) || [];
		for (const ds of datasets) {
			for (const v of ds.values || ds.data || []) {
				if (Math.abs(Number(v) || 0) > 0) {
					return true;
				}
			}
		}
		return false;
	}

	function show_no_data_placeholder(chart) {
		if (!chart || !chart.parent) {
			return;
		}
		$(chart.parent).html(`<div class="text-muted text-center p-4">${__("No Data")}</div>`);
	}

	if (frappe.Chart && frappe.Chart.prototype && frappe.Chart.prototype.update) {
		const _chart_update = frappe.Chart.prototype.update;
		frappe.Chart.prototype.update = function (data) {
			if (!chart_has_positive_total(data)) {
				show_no_data_placeholder(this);
				return this;
			}
			return _chart_update.call(this, data);
		};
	}

	if (frappe.views && frappe.views.ListView && frappe.views.ListView.prototype.render_header) {
		frappe.views.ListView.prototype.render_header = function (refresh_header = false) {
			if (refresh_header) {
				this.$result.find(".list-row-head").remove();
			}
			if (this.$result.find(".list-row-head").length === 0) {
				this.$result.prepend(this.get_header_html());
				const fl = this.filter_area && this.filter_area.filter_list;
				if (fl && fl.get_filter_value("_liked_by")) {
					this.$result.find(".list-liked-by-me").addClass("liked");
				}
			}
		};
	}
});
