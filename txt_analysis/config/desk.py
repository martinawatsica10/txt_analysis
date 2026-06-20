# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Desk navigation and fixture constants shared across server hooks and client scripts."""

from __future__ import annotations

WORKSPACE_NAME = "Txt Analysis"
WORKSPACE_LABEL = "Txt Analysis"
WORKSPACE_ROUTE = "txt-analysis"
LEGACY_WORKSPACE_ROUTE = "txt-analysis-home"
APP_HOME = f"/app/{WORKSPACE_ROUTE}"

KANBAN_BOARD_NAME = "TA Research Content Pipeline"
OVERVIEW_DASHBOARD_NAME = "TA Research Overview"

# Kanban columns for Research Content pipeline (install + list indicators).
RESEARCH_CONTENT_PIPELINE_COLUMNS: tuple[tuple[str, str], ...] = (
	("Capture", "Gray"),
	("Triage", "Blue"),
	("In Analysis", "Orange"),
	("Published", "Green"),
	("Archived", "Gray"),
)

# Standard Number Card document names (workspace + dashboard fixtures).
NUMBER_CARD_SOURCES = "TA Research Sources Count"
NUMBER_CARD_CONTENTS = "TA Research Contents Count"
NUMBER_CARD_ANALYSIS = "TA Content Analysis Count"
NUMBER_CARD_SUM_IMPORTANCE = "TA Sum Source Importance"
