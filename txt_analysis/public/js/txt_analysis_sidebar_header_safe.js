// Copyright (c) 2026, Txt Analysis and contributors
// Harden SidebarHeader dropdown rows: avoid <img src="undefined"> (404) when icon_url is missing.

(function () {
	const Ctor = frappe.ui.SidebarHeader;
	if (!Ctor || !Ctor.prototype || !Ctor.prototype.add_app_item) {
		return;
	}
	const orig = Ctor.prototype.add_app_item;
	Ctor.prototype.add_app_item = function (item) {
		if (item.is_divider) {
			if (this.dropdown_menu && this.dropdown_menu.length) {
				$(`<div class="dropdown-divider"></div>`).appendTo(this.dropdown_menu);
			}
			return;
		}
		if (!item.icon && !item.icon_url) {
			item = { ...item, icon: "folder" };
		}
		return orig.call(this, item);
	};
})();
