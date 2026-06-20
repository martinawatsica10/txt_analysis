# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Shared API authentication helpers."""

from __future__ import annotations

import frappe
from frappe import _


def require_desk_user() -> None:
	"""Reject Guest and other unauthenticated desk callers."""
	if frappe.session.user in (None, "Guest"):
		frappe.throw(_("Not permitted"), frappe.PermissionError)
