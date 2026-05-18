// Copyright (c) 2026, Txt Analysis and contributors
// Bundled vendor libraries (aligned with Frappe desk: frappe-charts, frappe-datatable).
// vis-network + vis-data replace the previous CDN load on the relationship map page.

import { Chart } from "frappe-charts/dist/frappe-charts.esm.js";
import DataTable from "frappe-datatable";
import { DataSet } from "vis-data";
import { Network } from "vis-network";

window.frappe = window.frappe || {};
window.frappe.txt_analysis = window.frappe.txt_analysis || {};
window.frappe.txt_analysis.Chart = Chart;
window.frappe.txt_analysis.DataTable = DataTable;

window.ta_vis = {
	DataSet,
	Network,
};
