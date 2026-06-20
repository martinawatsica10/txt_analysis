# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Interactive research network: sources, contents, analyses, and cross-references."""

from __future__ import annotations

from collections import deque
from typing import Any

import frappe
from frappe.utils import cint

from txt_analysis.api.auth import require_desk_user


def _clamp_limit(limit: int) -> int:
	return max(10, min(int(limit or 200), 400))


def _clamp_depth(depth: int) -> int:
	return max(1, min(int(depth or 1), 3))


def _permitted_research_content_names() -> set[str]:
	"""Names of Research Content rows the current user may read (see `get_list`)."""
	return set(frappe.get_list("Research Content", pluck="name", limit_page_length=0))


def _bfs_contents(
	center: str,
	depth: int,
	max_nodes: int,
	out_map: dict[str, list[tuple[str, str]]],
	inc_map: dict[str, list[tuple[str, str]]],
) -> set[str]:
	q: deque[tuple[str, int]] = deque([(center, 0)])
	seen: set[str] = {center}
	while q and len(seen) < max_nodes:
		name, d = q.popleft()
		if d >= depth:
			continue
		for other, _ in out_map.get(name, []):
			if other not in seen and len(seen) < max_nodes:
				seen.add(other)
				q.append((other, d + 1))
		for parent, _ in inc_map.get(name, []):
			if parent not in seen and len(seen) < max_nodes:
				seen.add(parent)
				q.append((parent, d + 1))
	return seen


def _network_cache_key(center: str | None, depth: int, limit: int) -> str:
	return f"ta:net:v1:{center or '-'}:{depth}:{limit}"


def _build_research_network(center_content: str | None, depth: int, limit: int) -> dict[str, Any]:
	limit_n = _clamp_limit(limit)
	depth_n = _clamp_depth(depth)

	permitted = _permitted_research_content_names()
	if not permitted:
		return {"nodes": [], "edges": []}

	# Only edges between two contents the user can read (avoids leaking relations).
	all_relations = frappe.get_all(
		"Research Content Relation",
		fields=("parent", "related_content", "relation_type"),
		filters={
			"parent": ["in", permitted],
			"related_content": ["in", permitted],
		},
		limit_page_length=0,
	)

	out_map: dict[str, list[tuple[str, str]]] = {}
	inc_map: dict[str, list[tuple[str, str]]] = {}
	for r in all_relations:
		p = r.get("parent")
		o = r.get("related_content")
		rel = r.get("relation_type") or ""
		if not p or not o:
			continue
		out_map.setdefault(p, []).append((o, rel))
		inc_map.setdefault(o, []).append((p, rel))

	if (
		center_content
		and frappe.db.exists("Research Content", center_content)
		and center_content in permitted
	):
		contents = _bfs_contents(center_content, depth_n, limit_n // 2, out_map, inc_map)
	else:
		# Deterministic sample when no center: stable order by name.
		contents = set(
			sorted(permitted)[: min(limit_n // 2, 120)],
		)

	if not contents:
		return {"nodes": [], "edges": []}

	if len(contents) > limit_n // 2:
		contents = set(sorted(contents)[: limit_n // 2])

	content_rows = frappe.get_list(
		"Research Content",
		filters={"name": ["in", list(contents)]},
		fields=["name", "title", "source", "importance", "content_status"],
		limit_page_length=0,
	)

	sources_needed = {r["source"] for r in content_rows if r.get("source")}
	source_rows: list[dict[str, Any]] = []
	if sources_needed:
		source_rows = frappe.get_list(
			"Research Source",
			filters={"name": ["in", list(sources_needed)]},
			fields=["name", "source_name", "importance", "country"],
			limit_page_length=0,
		)

	analysis_by_content: dict[str, list[dict[str, Any]]] = {}
	if contents:
		analyses = frappe.get_list(
			"Content Analysis",
			filters={"content": ["in", list(contents)]},
			fields=["name", "content", "classification"],
			limit_page_length=0,
		)
		for a in analyses:
			analysis_by_content.setdefault(a["content"], []).append(a)

	nodes: list[dict[str, Any]] = []
	edges: list[dict[str, Any]] = []

	def add_node(ident: str, label: str, group: str, title: str) -> None:
		nodes.append({"id": ident, "label": label[:80], "group": group, "title": title})

	for s in source_rows:
		sid = f"source:{s['name']}"
		sn = s.get("source_name") or s["name"]
		cc = s.get("country") or ""
		imp = s.get("importance") or 0
		add_node(sid, str(sn), "source", f"{sn} · {cc} · importance {imp}")

	for c in content_rows:
		cid = f"content:{c['name']}"
		ti = c.get("title") or c["name"]
		st = c.get("content_status") or ""
		imp = c.get("importance") or 0
		add_node(cid, str(ti), "content", f"{ti} · {st} · importance {imp}")
		if c.get("source"):
			edges.append({"from": f"source:{c['source']}", "to": cid, "label": "has item"})

	for cname, alist in analysis_by_content.items():
		for a in alist:
			aid = f"analysis:{a['name']}"
			cl = (a.get("classification") or "Analysis")[:40]
			add_node(aid, str(cl), "analysis", f"{a['name']}: {a.get('classification') or ''}")
			edges.append({"from": f"content:{cname}", "to": aid, "label": "analyzed as"})

	for p, outs in out_map.items():
		if p not in contents:
			continue
		for o, rel in outs:
			if o in contents:
				edges.append(
					{
						"from": f"content:{p}",
						"to": f"content:{o}",
						"label": rel or "related",
					},
				)

	connected: set[str] = set()
	for e in edges:
		connected.add(e["from"])
		connected.add(e["to"])
	nodes = [n for n in nodes if n["id"] in connected]

	return {"nodes": nodes, "edges": edges}


@frappe.whitelist()
def get_research_network(
	center_content: str | None = None,
	depth: int = 1,
	limit: int = 200,
	no_cache: int | str | None = None,
) -> dict[str, Any]:
	"""Return vis-network style nodes and edges.

	Only includes **Research Content** rows the user may read. Cross-content edges are
	loaded only when **both** endpoints are readable. Sources and analyses shown are
	those linked to those contents (via `get_list` / `get_all` on permitted keys).

	Responses are cached **per user** for ~75s unless ``no_cache=1`` (use after edits).
	"""
	require_desk_user()
	limit_n = _clamp_limit(limit)
	depth_n = _clamp_depth(depth)
	bust = cint(no_cache, 0)

	if not bust:
		key = _network_cache_key(center_content, depth_n, limit_n)
		cached = frappe.cache.get_value(key, user=frappe.session.user)
		if cached is not None:
			return cached

	out = _build_research_network(center_content, depth, limit)

	if not bust:
		frappe.cache.set_value(
			_network_cache_key(center_content, depth_n, limit_n),
			out,
			user=frappe.session.user,
			expires_in_sec=75,
		)
	return out
