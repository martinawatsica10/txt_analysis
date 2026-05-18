import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(__dirname, "..");

const copies = [
	[
		"node_modules/frappe-charts/dist/frappe-charts.min.css",
		"txt_analysis/public/css/ta_frappe_charts.css",
	],
	[
		"node_modules/frappe-datatable/dist/frappe-datatable.min.css",
		"txt_analysis/public/css/ta_frappe_datatable.css",
	],
	[
		"node_modules/vis-network/styles/vis-network.min.css",
		"txt_analysis/public/css/ta_vis_network.css",
	],
];

for (const [relFrom, relTo] of copies) {
	const from = path.join(root, relFrom);
	const to = path.join(root, relTo);
	fs.mkdirSync(path.dirname(to), { recursive: true });
	fs.copyFileSync(from, to);
}
