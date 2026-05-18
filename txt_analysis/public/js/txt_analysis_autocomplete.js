// Copyright (c) 2026, Txt Analysis and contributors
// For license information, please see license.txt

frappe.provide("txt_analysis.autocomplete");

/**
 * Attach Awesomplete to a single-line style Data / Small Text control.
 * Allows any value; suggestions are non-exclusive (desktop "existing + new entry").
 */
txt_analysis.autocomplete.attach_line_field = function (frm, fieldname, string_list) {
	const field = frm.fields_dict[fieldname];
	if (!field || !field.$input || typeof Awesomplete === "undefined") {
		return;
	}
	const input = field.$input.get(0);
	const list = (string_list || []).map(String);
	if (!input._txt_analysis_ac) {
		input._txt_analysis_ac = new Awesomplete(input, {
			minChars: 0,
			maxItems: 99,
			list: [],
			filter(text, input_val) {
				return Awesomplete.FILTER_CONTAINS(String(text), String(input_val || ""));
			},
		});
		field.$input.on("focus.txt_analysis_ac", function () {
			input._txt_analysis_ac.evaluate();
		});
	}
	input._txt_analysis_ac.list = list;
};

/**
 * Text / Text Editor fields that store comma- or semicolon-separated tokens:
 * match the *current* token (after the last separator), replace only that token on pick.
 */
txt_analysis.autocomplete.attach_token_field = function (frm, fieldname, string_list) {
	const field = frm.fields_dict[fieldname];
	if (!field || !field.$input || typeof Awesomplete === "undefined") {
		return;
	}
	const input = field.$input.get(0);
	const list = (string_list || []).map(String);
	if (!input._txt_analysis_ac_tok) {
		input._txt_analysis_ac_tok = new Awesomplete(input, {
			minChars: 0,
			maxItems: 99,
			list: [],
			filter(text, input_val) {
				const token = (String(input_val).match(/[^,;\n]*$/) || [""])[0];
				return Awesomplete.FILTER_CONTAINS(String(text), token.trim());
			},
			replace(text) {
				const picked =
					typeof text === "object" && text !== null
						? String(text.value ?? text.label ?? "")
						: String(text);
				const v = this.input.value;
				const m = v.match(/^([\s\S]*?)([^,;\n]*)$/);
				if (m) {
					const before = m[1];
					const add_sep = before.length && !/[;,]\s*$/.test(before);
					this.input.value = before + (add_sep ? ", " : "") + picked + ", ";
				} else {
					this.input.value = picked + ", ";
				}
			},
		});
		field.$input.on("focus.txt_analysis_ac_tok", function () {
			input._txt_analysis_ac_tok.evaluate();
		});
	}
	input._txt_analysis_ac_tok.list = list;
};

txt_analysis.autocomplete.load_and_bind = function (frm, config) {
	return frappe.call({ method: "txt_analysis.api.autocomplete.get_suggestions" }).then((r) => {
		const msg = r.message || {};
		(config || []).forEach((row) => {
			const bucket = msg[row.bucket] || {};
			const values = bucket[row.field] || [];
			if (row.mode === "token") {
				txt_analysis.autocomplete.attach_token_field(frm, row.frm_field, values);
			} else {
				txt_analysis.autocomplete.attach_line_field(frm, row.frm_field, values);
			}
		});
	});
};
