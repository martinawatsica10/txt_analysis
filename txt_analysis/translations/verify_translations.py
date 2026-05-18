#!/usr/bin/env python3
# Copyright (c) 2026, Txt Analysis and contributors
"""Static verification that txt_analysis UI strings are translatable.

Checks (no database / site required):
  1. Python: no user-facing frappe.throw/msgprint using a raw string literal
     (must use _() or gettext wrapper).
  2. JavaScript: no frappe.msgprint/show_alert with a raw English string
     (must use __()).
  3. JSON fixtures: label / title / description resolve via txt_analysis
     translations/ar.csv and/or Frappe core translations/ar.csv (merged lookup).

Run from bench root:

    ./env/bin/python apps/txt_analysis/txt_analysis/translations/verify_translations.py

Exit code 1 if any check fails.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG_ROOT = HERE.parents[1]  # apps/txt_analysis/txt_analysis (Python package root)
REPO_ROOT = HERE.parents[2]  # apps/txt_analysis (git repo root)
AR_CSV = HERE / "ar.csv"

PY_SKIP_DIRS = {"__pycache__", "node_modules", ".git"}
JS_SKIP_PARTS = ("node_modules", "bundles/", ".bundle.")


def _read_csv_keys(path: Path) -> set[str]:
	if not path.is_file():
		return set()
	out: set[str] = set()
	for row in csv.reader(path.read_text(encoding="utf-8").splitlines()):
		if row and row[0].strip():
			out.add(row[0].strip())
	return out


def load_ar_keys() -> set[str]:
	"""Fixture strings must appear in txt_analysis or Frappe core ar.csv."""
	if not AR_CSV.is_file():
		raise SystemExit(f"Missing {AR_CSV}")
	keys = _read_csv_keys(AR_CSV)
	frappe_ar = REPO_ROOT.parent / "frappe" / "frappe" / "translations" / "ar.csv"
	keys |= _read_csv_keys(frappe_ar)
	return keys


def count_txt_analysis_keys() -> int:
	return len(_read_csv_keys(AR_CSV))


def iter_py_files():
	for p in PKG_ROOT.rglob("*.py"):
		if any(part in PY_SKIP_DIRS for part in p.parts):
			continue
		if p.name == "verify_translations.py":
			continue
		yield p


def check_python() -> list[str]:
	"""frappe.throw( or frappe.msgprint( must not be followed by a raw quote before _."""
	errors: list[str] = []
	# throw/msgprint then optional whitespace then " or ' but not _(
	pat_throw = re.compile(r"frappe\.throw\(\s*(?!_)\s*[\"']")
	pat_msg = re.compile(r"frappe\.msgprint\(\s*(?!_)\s*[\"']")
	for p in iter_py_files():
		text = p.read_text(encoding="utf-8")
		for i, line in enumerate(text.splitlines(), 1):
			if pat_throw.search(line) or pat_msg.search(line):
				errors.append(f"{p.relative_to(REPO_ROOT)}:{i}: raw string in throw/msgprint")
	return errors


def iter_js_files():
	base = PKG_ROOT / "public" / "js"
	if not base.is_dir():
		return
	for p in base.rglob("*.js"):
		s = str(p)
		if any(skip in s for skip in JS_SKIP_PARTS):
			continue
		yield p
	# module pages under txt_analysis/txt_analysis/*/*.js
	for p in (PKG_ROOT / "txt_analysis").rglob("*.js"):
		if any(skip in str(p) for skip in JS_SKIP_PARTS):
			continue
		yield p


def check_javascript() -> list[str]:
	errors: list[str] = []
	# msgprint(" or msgprint(' without preceding __
	pat_msg = re.compile(r"(?<!__)frappe\.msgprint\(\s*[\"']")
	for p in iter_js_files():
		text = p.read_text(encoding="utf-8")
		for i, line in enumerate(text.splitlines(), 1):
			if pat_msg.search(line):
				errors.append(f"{p.relative_to(REPO_ROOT)}:{i}: frappe.msgprint with raw string")
			# show_alert({ message: "X" — allow if line has __(
			if "show_alert" in line and "message:" in line and re.search(r'message:\s*["\']', line):
				if "__(" not in line:
					errors.append(f"{p.relative_to(REPO_ROOT)}:{i}: show_alert message not wrapped in __()")
	return errors


def walk_json_strings(obj, path: str, out: list[tuple[str, str]]):
	"""Collect (json_path, string) for label, title, description fields."""
	if isinstance(obj, dict):
		for k, v in obj.items():
			p = f"{path}.{k}" if path else k
			if k in ("label", "title", "description") and isinstance(v, str) and v.strip():
				out.append((p, v.strip()))
			if k == "content" and isinstance(v, str) and v.strip().startswith("["):
				try:
					blocks = json.loads(v)
					for bi, b in enumerate(blocks):
						if not isinstance(b, dict):
							continue
						data = b.get("data") or {}
						if isinstance(data, dict) and data.get("text"):
							out.append((f"{p}[block{bi}].text", data["text"]))
				except json.JSONDecodeError:
					pass
			walk_json_strings(v, p, out)
	elif isinstance(obj, list):
		for idx, item in enumerate(obj):
			walk_json_strings(item, f"{path}[{idx}]", out)


def iter_fixture_json():
	for p in PKG_ROOT.rglob("*.json"):
		if "node_modules" in p.parts or "package" in p.name:
			continue
		# only module fixtures (workspace, doctype, report, ...)
		try:
			rel = p.relative_to(PKG_ROOT)
		except ValueError:
			continue
		if str(rel).startswith("public"):
			continue
		yield p


def check_json_vs_csv(ar_keys: set[str]) -> list[str]:
	errors: list[str] = []
	# DocType field "label" inside fields[] is translatable — include via walk
	for p in iter_fixture_json():
		try:
			data = json.loads(p.read_text(encoding="utf-8"))
		except json.JSONDecodeError:
			continue
		found: list[tuple[str, str]] = []
		walk_json_strings(data, "", found)
		for jpath, s in found:
			# Skip pure technical / empty / non-UI
			if len(s) < 2:
				continue
			if s.isdigit():
				continue
			# HTML headers: inner text is translated; allow &amp; form in JSON
			plain = re.sub(r"<[^>]+>", " ", s)
			plain = " ".join(plain.split())
			candidates = {s, plain}
			if "&amp;" in s:
				candidates.add(s.replace("&amp;", "&"))
			# Per visible segment (headers often combine one phrase)
			for part in re.split(r"\s*[|:·]\s*", plain):
				p2 = part.strip()
				if len(p2) > 2:
					candidates.add(p2)
			if not (candidates & ar_keys):
				errors.append(f"{p.relative_to(REPO_ROOT)} [{jpath}]: no translation key for {s[:100]!r}")
	return errors


def main() -> int:
	ar_keys = load_ar_keys()
	py_e = check_python()
	js_e = check_javascript()
	json_e = check_json_vs_csv(ar_keys)

	all_e = py_e + js_e + json_e
	if not all_e:
		print(
			f"verify_translations: OK (txt_analysis ar.csv: {count_txt_analysis_keys()} keys; "
			f"merged lookup: {len(ar_keys)} keys; no issues found)."
		)
		return 0

	print("verify_translations: FAILED", file=sys.stderr)
	for e in all_e:
		print(f"  {e}", file=sys.stderr)
	print(f"\nTotal issues: {len(all_e)}", file=sys.stderr)
	return 1


if __name__ == "__main__":
	sys.exit(main())
