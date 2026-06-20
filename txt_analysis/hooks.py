app_name = "txt_analysis"
app_title = "Txt Analysis"
app_publisher = "Txt Analysis"
app_description = "Txt Analysis"
app_email = "txt_analysis@gi.com"
app_license = "mit"

add_to_apps_screen = [
	{
		"name": "txt_analysis",
		"title": "Txt Analysis",
		"route": "/app/txt-analysis",
		"logo": "/assets/txt_analysis/images/txt_analysis_logo.svg",
		"has_permission": "txt_analysis.config.has_app_permission",
	},
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "txt_analysis",
# 		"logo": "/assets/txt_analysis/logo.png",
# 		"title": "Txt Analysis",
# 		"route": "/txt_analysis",
# 		"has_permission": "txt_analysis.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/txt_analysis/css/txt_analysis.css"
app_include_css = ["/assets/txt_analysis/css/ta_research_calendar.css"]
app_include_js = [
	"/assets/txt_analysis/js/txt_analysis_desk_config.js",
	"/assets/txt_analysis/js/txt_analysis_desk_api_error_compat.js",
	"/assets/txt_analysis/js/txt_analysis_sidebar_header_safe.js",
	"/assets/txt_analysis/js/txt_analysis_desk_charts_list_fix.js",
	"/assets/txt_analysis/js/txt_analysis_autocomplete.js",
	"/assets/txt_analysis/js/txt_analysis_list_shared.js",
	"/assets/txt_analysis/js/txt_analysis_desk_shortcuts.js",
	"/assets/txt_analysis/js/ta_frappe_native_desk.js",
]

# include js, css files in header of web template
# web_include_css = "/assets/txt_analysis/css/txt_analysis.css"
# web_include_js = "/assets/txt_analysis/js/txt_analysis.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "txt_analysis/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# Relationship map page: load vis-network/DataSet bundle before page script (sets window.ta_vis).
page_js = {"research-network": "public/js/bundles/ta_desk_libs.bundle.js"}
page_css = {"research-network": "public/css/ta_vis_network.css"}

# Form client scripts live next to each DocType (module/doctype/<scrub>/<scrub>.js); see Frappe FormMeta.add_code.
# doctype_js = {"DocType": "public/js/optional_extra.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "txt_analysis/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Sync standard Dashboard / Dashboard Chart / Number Card JSON from the module folder on migrate.
importable_doctypes = ["Dashboard", "Dashboard Chart", "Number Card"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "txt_analysis.utils.jinja_methods",
# 	"filters": "txt_analysis.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "txt_analysis.install.before_install"
# after_install = "txt_analysis.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "txt_analysis.uninstall.before_uninstall"
# after_uninstall = "txt_analysis.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "txt_analysis.utils.before_app_install"
# after_app_install = "txt_analysis.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "txt_analysis.utils.before_app_uninstall"
# after_app_uninstall = "txt_analysis.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "txt_analysis.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "txt_analysis.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Research Content": {"on_update": "txt_analysis.utils.file_folders.document_on_update"},
	"Research Source": {"on_update": "txt_analysis.utils.file_folders.document_on_update"},
	"Content Analysis": {"on_update": "txt_analysis.utils.file_folders.document_on_update"},
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	"daily": [
		"txt_analysis.tasks.daily",
	],
}

# Testing
# -------

# before_tests = "txt_analysis.install.before_tests"

# Re-import module workspace (charts, shortcuts, layout) after each migrate so Desk edits
# do not permanently replace the shipped command center.
after_migrate = ["txt_analysis.install.after_migrate"]

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "txt_analysis.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "txt_analysis.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "txt_analysis.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["txt_analysis.utils.before_request"]
# after_request = ["txt_analysis.utils.after_request"]

# Job Events
# ----------
# before_job = ["txt_analysis.utils.before_job"]
# after_job = ["txt_analysis.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"txt_analysis.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# Require all whitelisted methods to have type annotations
require_type_annotated_api_methods = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
