# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

from frappe import _


def get_data():
	return {
		"transactions": [
			{"label": _("Contents"), "items": ["Research Content"]},
		],
		"non_standard_fieldnames": {
			"Research Content": "source",
		},
	}
