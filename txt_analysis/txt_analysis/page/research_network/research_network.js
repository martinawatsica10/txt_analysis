// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.pages["research-network"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Research relationship map"),
		single_column: true,
	});

	page.set_secondary_action(__("Refresh"), () => load_network(true));

	page.add_inner_button(__("Export JSON"), () => export_payload("json"));
	page.add_inner_button(__("Export nodes CSV"), () => export_payload("csv"));

	const center_field = page.add_field({
		fieldname: "center_content",
		fieldtype: "Link",
		label: __("Focus content (optional)"),
		options: "Research Content",
	});
	const depth_field = page.add_field({
		fieldname: "depth",
		fieldtype: "Int",
		label: __("Cross-reference depth"),
		default: 1,
	});
	depth_field.set_value(1);

	const limit_field = page.add_field({
		fieldname: "graph_limit",
		fieldtype: "Select",
		label: __("Graph budget"),
		options: ["120", "220", "400"],
		default: "220",
	});

	page.add_field({
		fieldname: "show_sources",
		fieldtype: "Check",
		label: __("Show sources"),
		default: 1,
	});
	page.add_field({
		fieldname: "show_contents",
		fieldtype: "Check",
		label: __("Show contents"),
		default: 1,
	});
	page.add_field({
		fieldname: "show_analysis",
		fieldtype: "Check",
		label: __("Show analysis nodes"),
		default: 1,
	});

	const preset = sessionStorage.getItem("ta_network_center");
	if (preset) {
		sessionStorage.removeItem("ta_network_center");
		center_field.set_value(preset);
	}

	$(`<div class="small text-muted mb-3">
		${__(
			"Blue: sources. Green: research contents. Orange: analysis rows. Drag to pan, scroll to zoom. Double-click a node to open its document. Toggle node groups to simplify dense graphs."
		)}
	</div>`).appendTo(page.main);

	const net_container = $(
		`<div id="ta-vis-network" style="height:72vh;border:1px solid var(--border-color);border-radius:var(--border-radius);background:var(--fg-color);"></div>`
	);
	net_container.appendTo(page.main);

	let network = null;
	let last_payload = { nodes: [], edges: [] };

	function load_vis(callback) {
		if (window.ta_vis && window.ta_vis.Network) {
			callback();
			return;
		}
		frappe.msgprint({
			title: __("Network library not available"),
			message: __(
				"The relationship map requires the bundled vis-network assets. Run bench build --app txt_analysis after installing Node dependencies (yarn install in the txt_analysis app folder)."
			),
			indicator: "red",
		});
	}

	function load_network(bust_cache) {
		frappe.call({
			method: "txt_analysis.api.graph.get_research_network",
			args: {
				center_content: center_field.get_value() || null,
				depth: cint(depth_field.get_value()) || 1,
				limit: cint(limit_field.get_value(), 220) || 220,
				no_cache: bust_cache ? 1 : 0,
			},
			freeze: true,
			callback: (r) => {
				last_payload = r.message || { nodes: [], edges: [] };
				render_graph(last_payload.nodes || [], last_payload.edges || []);
			},
		});
	}

	function filter_by_groups(nodes, edges) {
		const g = (fn) => cint(page.fields_dict[fn]?.get_value?.() ?? 1);
		const allow = new Set();
		if (g("show_sources")) {
			allow.add("source");
		}
		if (g("show_contents")) {
			allow.add("content");
		}
		if (g("show_analysis")) {
			allow.add("analysis");
		}
		const id_ok = new Set((nodes || []).filter((n) => allow.has(n.group)).map((n) => n.id));
		const e2 = (edges || []).filter((e) => id_ok.has(e.from) && id_ok.has(e.to));
		const connected = new Set();
		for (const e of e2) {
			connected.add(e.from);
			connected.add(e.to);
		}
		const n2 = (nodes || []).filter((n) => connected.has(n.id));
		return { nodes: n2, edges: e2 };
	}

	function render_graph(nodes, edges) {
		load_vis(() => {
			const vis = window.ta_vis;
			const { nodes: n2, edges: e2 } = filter_by_groups(nodes, edges);
			const data_nodes = new vis.DataSet(
				n2.map((n) => ({
					id: n.id,
					label: n.label,
					group: n.group,
					title: n.title || n.label,
				}))
			);
			const data_edges = new vis.DataSet(
				e2.map((e, i) => ({
					id: `e${i}`,
					from: e.from,
					to: e.to,
					label: e.label || "",
					arrows: "to",
					font: { align: "middle", size: 10 },
				}))
			);

			const options = {
				layout: {
					improvedLayout: false,
				},
				nodes: {
					shape: "dot",
					size: 18,
					font: { size: 13 },
					borderWidth: 1,
				},
				edges: {
					smooth: { type: "continuous" },
					color: { inherit: "from" },
				},
				physics: {
					enabled: true,
					stabilization: { iterations: 120 },
				},
				groups: {
					source: { color: { background: "#97C2FC", border: "#2B6CB0" } },
					content: { color: { background: "#9AE6B4", border: "#276749" } },
					analysis: { color: { background: "#FBD38D", border: "#C05621" } },
				},
			};

			if (network) {
				network.destroy();
			}
			network = new vis.Network(
				net_container[0],
				{ nodes: data_nodes, edges: data_edges },
				options
			);

			network.on("doubleClick", (p) => {
				if (!p.nodes.length) {
					return;
				}
				const raw = p.nodes[0];
				const idx = raw.indexOf(":");
				if (idx < 1) {
					return;
				}
				const kind = raw.slice(0, idx);
				const name = raw.slice(idx + 1);
				if (kind === "content") {
					frappe.set_route("Form", "Research Content", name);
				} else if (kind === "source") {
					frappe.set_route("Form", "Research Source", name);
				} else if (kind === "analysis") {
					frappe.set_route("Form", "Content Analysis", name);
				}
			});
		});
	}

	function export_payload(kind) {
		const raw = last_payload || { nodes: [], edges: [] };
		const { nodes, edges } = filter_by_groups(raw.nodes || [], raw.edges || []);
		if (!(nodes && nodes.length)) {
			frappe.msgprint(__("No nodes to export — refresh or relax filters."));
			return;
		}
		if (kind === "json") {
			const blob = new Blob([JSON.stringify({ nodes, edges }, null, 2)], {
				type: "application/json;charset=utf-8",
			});
			const url = URL.createObjectURL(blob);
			const a = document.createElement("a");
			a.href = url;
			a.download = `ta_research_network_${frappe.datetime.nowdate()}.json`;
			a.click();
			URL.revokeObjectURL(url);
		} else {
			const headers = ["id", "label", "group", "title"];
			const lines = [headers.join(",")];
			for (const n of nodes) {
				const row = [n.id, n.label, n.group, n.title || n.label || ""].map((cell) => {
					const s = String(cell ?? "").replace(/"/g, '""');
					return `"${s}"`;
				});
				lines.push(row.join(","));
			}
			const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
			const url = URL.createObjectURL(blob);
			const a = document.createElement("a");
			a.href = url;
			a.download = `ta_research_network_nodes_${frappe.datetime.nowdate()}.csv`;
			a.click();
			URL.revokeObjectURL(url);
		}
		frappe.show_alert({ message: __("Export started"), indicator: "green" });
	}

	function reapply_filters() {
		render_graph(last_payload.nodes || [], last_payload.edges || []);
	}

	if (center_field.$input) {
		center_field.$input.on("change blur", () => load_network());
	}
	if (depth_field.$input) {
		depth_field.$input.on("change", () => load_network());
	}
	if (limit_field.$input) {
		limit_field.$input.on("change", () => load_network());
	}
	for (const fn of ["show_sources", "show_contents", "show_analysis"]) {
		const f = page.fields_dict[fn];
		if (f?.$input) {
			f.$input.on("change", reapply_filters);
		}
	}

	frappe.breadcrumbs.add("Txt Analysis");
	load_network(false);
};
