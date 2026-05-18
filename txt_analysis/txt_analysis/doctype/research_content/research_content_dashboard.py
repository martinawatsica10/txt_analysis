# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

from frappe import _


def get_data():
	return {
		"transactions": [
			{"label": _("Analysis"), "items": ["Content Analysis"]},
		],
		"non_standard_fieldnames": {
			"Content Analysis": "content",
		},
	}
