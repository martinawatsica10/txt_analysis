// Copyright (c) 2026, Txt Analysis and contributors
// Desk calls frappe.request.report_error() on HTTP 500, which does JSON.parse on the body.
// If the server returns HTML (proxy, Werkzeug page, or rare Accept-header edge cases), that throws
// and hides the real failure. Degrade gracefully and point users to the Network response.
//
// Also guard frappe.datetime.convert_to_user_tz: undefined dates reach prettyDate and trigger
// moment deprecation / invalid tz parsing.

$(document).on("startup", function () {
	if (frappe.datetime && typeof frappe.datetime.convert_to_user_tz === "function") {
		const _ctz = frappe.datetime.convert_to_user_tz.bind(frappe.datetime);
		frappe.datetime.convert_to_user_tz = function (date, format) {
			if (date == null || date === "") {
				return format === false ? moment.invalid() : "";
			}
			return _ctz(date, format);
		};
	}

	if (!frappe.request || typeof frappe.request.report_error !== "function") {
		return;
	}
	const _report_error = frappe.request.report_error.bind(frappe.request);
	frappe.request.report_error = function (xhr, request_opts) {
		const raw = xhr.responseText;
		try {
			JSON.parse(raw == null || raw === "" ? "null" : raw);
		} catch (e) {
			frappe.msgprint({
				title: __("Server error"),
				indicator: "red",
				message: __(
					"The server returned a non-JSON response (HTTP {0}). Open Developer Tools → Network, select the failed request (e.g. savedocs), and read the Response tab to see the real error.",
					[String(xhr.status || "?")]
				),
			});
			console.error("Non-JSON error response (savedocs / API):", raw);
			return;
		}
		return _report_error(xhr, request_opts);
	};
});
