#!/usr/bin/env python3
# Copyright (c) 2026, Txt Analysis and contributors
"""Regenerate ar.csv / fr.csv from English keys + full AR/FR maps.

Run from bench root:

    ./env/bin/python apps/txt_analysis/txt_analysis/translations/regenerate_csvs.py

Refresh keys with:

    bench get-untranslated --app txt_analysis --all ar /tmp/ta_en.txt
    sort /tmp/ta_en.txt -o apps/txt_analysis/_en_keys_for_i18n.txt

`main()` merges those keys with any legacy entries still in TR_AR so CSVs stay complete.
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS_PATH = HERE.parent.parent / "_en_keys_for_i18n.txt"
OUT_AR = HERE / "ar.csv"
OUT_FR = HERE / "fr.csv"

# fmt: off
TR_AR: dict[str, str] = {
	"About": "حول",
	"Accounts": "الحسابات",
	"Action Description": "وصف الإجراء",
	"Action Type": "نوع الإجراء",
	"Analysis by classification": "التحليل حسب التصنيف",
	"Analysis coverage": "تغطية التحليل",
	"Analysis Date": "تاريخ التحليل",
	"Analysis Doc": "مستند التحليل",
	"Analysis rows": "صفوف التحليل",
	"Analytics": "التحليلات",
	"Analyzed": "تم تحليله",
	"Analyzed Contents": "محتويات تم تحليلها",
	"Archived": "مؤرشف",
	"Avg Content Importance": "متوسط أهمية المحتوى",
	"Avg Source Importance": "متوسط أهمية المصدر",
	"Body": "المتن",
	"Capture": "التقاط",
	"City": "المدينة",
	"Classification": "التصنيف",
	"Cnt Importance": "أهمية المحتوى",
	"Content": "المحتوى",
	"Content Analysis": "تحليل المحتوى",
	"Content Analysis Rows": "صفوف تحليل المحتوى",
	"Content Count": "عدد المحتويات",
	"Content Date": "تاريخ المحتوى",
	"Content Doc": "مستند المحتوى",
	"Content over time": "المحتوى عبر الزمن",
	"Content pipeline": "مسار المحتوى",
	"Content Preview": "معاينة المحتوى",
	"Contents": "المحتويات",
	"Contents w/ analysis": "محتويات مع تحليل",
	"Contents With Analysis": "محتويات بها تحليل",
	"Context": "السياق",
	"Coordinates": "الإحداثيات",
	"Count": "العدد",
	"Country": "البلد",
	"Coverage %": "نسبة التغطية %",
	"Created": "تاريخ الإنشاء",
	"Data Export": "تصدير البيانات",
	"Data Import": "استيراد البيانات",
	"Date Entry": "تاريخ الإدخال",
	"Description": "الوصف",
	"Desk User": "مستخدم المكتب",
	"Details": "التفاصيل",
	"Field Name": "اسم الحقل",
	"File": "ملف",
	"Frappe Support": "دعم Frappe",
	"Full library export": "تصدير المكتبة كاملة",
	"Importance": "الأهمية",
	"In Analysis": "قيد التحليل",
	"IP Address": "عنوان IP",
	"Keyboard Shortcuts": "اختصارات لوحة المفاتيح",
	"Latitude/longitude or combined string (maps SQLite list_coordinates).": "خط عرض/طول أو سلسلة مجمّعة (مطابقة list_coordinates في SQLite).",
	"Link / Reference": "رابط / مرجع",
	"Metric": "المؤشر",
	"Missing analysis": "تحليل مفقود",
	"More reports & tools (sidebar)": "المزيد من التقارير والأدوات (الشريط الجانبي)",
	"New Research Content": "محتوى بحث جديد",
	"New Value": "قيمة جديدة",
	"Not analyzed": "غير محلّل",
	"Note": "ملاحظة",
	"Old Value": "قيمة قديمة",
	"Ownership": "الملكية",
	"People": "الأشخاص",
	"Pipeline status": "حالة مسار العمل",
	"Places": "الأماكن",
	"Primary Attachment": "المرفق الرئيسي",
	"Print Format": "تنسيق الطباعة",
	"Published": "منشور",
	"Quick access: lists, pipeline, dashboards & reports": "وصول سريع: القوائم، المسار، لوحات المعلومات والتقارير",
	"Recent activity": "النشاط الأخير",
	"Recent Research Content": "أحدث محتوى بحث",
	"Record ID": "معرّف السجل",
	"Research Content": "محتوى البحث",
	"Research Contents": "محتويات البحث",
	"Research Source": "مصدر البحث",
	"Research Sources": "مصادر البحث",
	"Session ID": "معرّف الجلسة",
	"Sides": "الجهات",
	"Single primary file; add more attachments via the sidebar File list after save.": "ملف رئيسي واحد؛ أضف مرفقات من قائمة الملفات في الشريط الجانبي بعد الحفظ.",
	"Source": "المصدر",
	"Source Doc": "مستند المصدر",
	"Source Name": "اسم المصدر",
	"Sources": "المصادر",
	"Sources by type": "المصادر حسب النوع",
	"Sources dashboard": "لوحة المصادر",
	"Sources (rows)": "المصادر (صفوف)",
	"Sources With Content": "مصادر لها محتوى",
	"Source Type": "نوع المصدر",
	"Src Importance": "أهمية المصدر",
	"Summary Metrics": "ملخص المؤشرات",
	"System Health": "صحة النظام",
	"System Manager": "مدير النظام",
	"TA Analysis Coverage": "TA تغطية التحليل",
	"Table Name": "اسم الجدول",
	"TA Classification Distribution": "TA توزيع التصنيفات",
	"TA Classification Overview": "TA نظرة عامة على التصنيف",
	"TA Content Analysis Count": "TA عدد تحليلات المحتوى",
	"TA Content By Source": "TA المحتوى حسب المصدر",
	"TA Content Without Analysis": "TA محتوى بلا تحليل",
	"TA Countries Overview": "TA نظرة عامة على البلدان",
	"TA Geographic Distribution": "TA التوزيع الجغرافي",
	"TA Overview Dashboard": "TA لوحة النظرة العامة",
	"TA Research Content Pipeline": "TA مسار محتوى البحث",
	"TA Research Contents Count": "TA عدد محتويات البحث",
	"TA Research Content Trend": "TA اتجاه محتوى البحث",
	"TA Research Full Data": "TA بيانات البحث الكاملة",
	"TA Research Overview": "TA نظرة عامة على البحث",
	"TA Research Sources Count": "TA عدد مصادر البحث",
	"Target": "الهدف",
	"TA Sources By Country": "TA المصادر حسب البلد",
	"TA Sources By Type": "TA المصادر حسب النوع",
	"TA Source Types Distribution": "TA توزيع أنواع المصادر",
	"TA Summary Metrics": "TA ملخص المؤشرات",
	"TA Top Sources By Importance": "TA أهم المصادر حسب الأهمية",
	"Timestamp": "الطابع الزمني",
	"Title": "العنوان",
	"Total Analysis Rows": "إجمالي صفوف التحليل",
	"Total contents": "إجمالي المحتويات",
	"Total Contents": "إجمالي المحتويات",
	"Total Sources": "إجمالي المصادر",
	"Triage": "الفرز",
	"Txt Analysis": "تحليل النصوص",
	"Txt Analysis: Analysis coverage report": "تحليل النصوص: تقرير تغطية التحليل",
	"Txt Analysis: Content Analysis": "تحليل النصوص: تحليل المحتوى",
	"Txt Analysis: Content Kanban": "تحليل النصوص: كانبان المحتوى",
	"Txt Analysis: Full data report": "تحليل النصوص: تقرير البيانات الكاملة",
	"Txt Analysis: New Research Content": "تحليل النصوص: محتوى بحث جديد",
	"Txt Analysis: Overview dashboard": "تحليل النصوص: لوحة النظرة العامة",
	"Txt Analysis: Research Contents": "تحليل النصوص: محتويات البحث",
	"Txt Analysis: Research Source dashboard view": "تحليل النصوص: عرض لوحة مصادر البحث",
	"Txt Analysis: Research Sources": "تحليل النصوص: مصادر البحث",
	"Txt Analysis: Summary metrics report": "تحليل النصوص: تقرير ملخص المؤشرات",
	"Type": "النوع",
	"Value": "القيمة",
	"Values": "القيم",
}

TR_FR: dict[str, str] = {
	"About": "À propos",
	"Accounts": "Comptes",
	"Action Description": "Description de l’action",
	"Action Type": "Type d’action",
	"Analysis by classification": "Analyse par classification",
	"Analysis coverage": "Couverture d’analyse",
	"Analysis Date": "Date d’analyse",
	"Analysis Doc": "Document d’analyse",
	"Analysis rows": "Lignes d’analyse",
	"Analytics": "Analytique",
	"Analyzed": "Analysé",
	"Analyzed Contents": "Contenus analysés",
	"Archived": "Archivé",
	"Avg Content Importance": "Importance moyenne du contenu",
	"Avg Source Importance": "Importance moyenne de la source",
	"Body": "Corps",
	"Capture": "Capture",
	"City": "Ville",
	"Classification": "Classification",
	"Cnt Importance": "Importance (contenu)",
	"Content": "Contenu",
	"Content Analysis": "Analyse de contenu",
	"Content Analysis Rows": "Lignes d’analyse de contenu",
	"Content Count": "Nombre de contenus",
	"Content Date": "Date du contenu",
	"Content Doc": "Document de contenu",
	"Content over time": "Contenu dans le temps",
	"Content pipeline": "Pipeline de contenu",
	"Content Preview": "Aperçu du contenu",
	"Contents": "Contenus",
	"Contents w/ analysis": "Contenus avec analyse",
	"Contents With Analysis": "Contenus avec analyse",
	"Context": "Contexte",
	"Coordinates": "Coordonnées",
	"Count": "Nombre",
	"Country": "Pays",
	"Coverage %": "Couverture %",
	"Created": "Créé",
	"Data Export": "Export de données",
	"Data Import": "Import de données",
	"Date Entry": "Date de saisie",
	"Description": "Description",
	"Desk User": "Utilisateur Desk",
	"Details": "Détails",
	"Field Name": "Nom du champ",
	"File": "Fichier",
	"Frappe Support": "Support Frappe",
	"Full library export": "Export complet de la bibliothèque",
	"Importance": "Importance",
	"In Analysis": "En analyse",
	"IP Address": "Adresse IP",
	"Keyboard Shortcuts": "Raccourcis clavier",
	"Latitude/longitude or combined string (maps SQLite list_coordinates).": "Latitude/longitude ou chaîne combinée (équivalent SQLite list_coordinates).",
	"Link / Reference": "Lien / Référence",
	"Metric": "Indicateur",
	"Missing analysis": "Analyse manquante",
	"More reports & tools (sidebar)": "Autres rapports et outils (barre latérale)",
	"New Research Content": "Nouveau contenu de recherche",
	"New Value": "Nouvelle valeur",
	"Not analyzed": "Non analysé",
	"Note": "Note",
	"Old Value": "Ancienne valeur",
	"Ownership": "Propriété",
	"People": "Personnes",
	"Pipeline status": "Statut du pipeline",
	"Places": "Lieux",
	"Primary Attachment": "Pièce jointe principale",
	"Print Format": "Format d’impression",
	"Published": "Publié",
	"Quick access: lists, pipeline, dashboards & reports": "Accès rapide : listes, pipeline, tableaux de bord et rapports",
	"Recent activity": "Activité récente",
	"Recent Research Content": "Contenu de recherche récent",
	"Record ID": "ID d’enregistrement",
	"Research Content": "Contenu de recherche",
	"Research Contents": "Contenus de recherche",
	"Research Source": "Source de recherche",
	"Research Sources": "Sources de recherche",
	"Session ID": "ID de session",
	"Sides": "Côtés",
	"Single primary file; add more attachments via the sidebar File list after save.": "Un fichier principal ; ajoutez des pièces jointes via la liste Fichiers de la barre latérale après enregistrement.",
	"Source": "Source",
	"Source Doc": "Document source",
	"Source Name": "Nom de la source",
	"Sources": "Sources",
	"Sources by type": "Sources par type",
	"Sources dashboard": "Tableau des sources",
	"Sources (rows)": "Sources (lignes)",
	"Sources With Content": "Sources avec contenu",
	"Source Type": "Type de source",
	"Src Importance": "Importance source",
	"Summary Metrics": "Synthèse des indicateurs",
	"System Health": "État du système",
	"System Manager": "Gestionnaire système",
	"TA Analysis Coverage": "TA — Couverture d’analyse",
	"Table Name": "Nom de la table",
	"TA Classification Distribution": "TA — Distribution des classifications",
	"TA Classification Overview": "TA — Vue d’ensemble des classifications",
	"TA Content Analysis Count": "TA — Nombre d’analyses de contenu",
	"TA Content By Source": "TA — Contenu par source",
	"TA Content Without Analysis": "TA — Contenu sans analyse",
	"TA Countries Overview": "TA — Vue d’ensemble des pays",
	"TA Geographic Distribution": "TA — Distribution géographique",
	"TA Overview Dashboard": "TA — Tableau de bord d’ensemble",
	"TA Research Content Pipeline": "TA — Pipeline de contenu de recherche",
	"TA Research Contents Count": "TA — Nombre de contenus de recherche",
	"TA Research Content Trend": "TA — Tendance du contenu de recherche",
	"TA Research Full Data": "TA — Données complètes de recherche",
	"TA Research Overview": "TA — Vue d’ensemble de la recherche",
	"TA Research Sources Count": "TA — Nombre de sources de recherche",
	"Target": "Cible",
	"TA Sources By Country": "TA — Sources par pays",
	"TA Sources By Type": "TA — Sources par type",
	"TA Source Types Distribution": "TA — Distribution des types de sources",
	"TA Summary Metrics": "TA — Synthèse des indicateurs",
	"TA Top Sources By Importance": "TA — Principales sources par importance",
	"Timestamp": "Horodatage",
	"Title": "Titre",
	"Total Analysis Rows": "Total des lignes d’analyse",
	"Total contents": "Total des contenus",
	"Total Contents": "Total des contenus",
	"Total Sources": "Total des sources",
	"Triage": "Tri",
	"Txt Analysis": "Analyse de textes",
	"Txt Analysis: Analysis coverage report": "Analyse de textes : rapport de couverture d’analyse",
	"Txt Analysis: Content Analysis": "Analyse de textes : analyse de contenu",
	"Txt Analysis: Content Kanban": "Analyse de textes : Kanban contenu",
	"Txt Analysis: Full data report": "Analyse de textes : rapport données complètes",
	"Txt Analysis: New Research Content": "Analyse de textes : nouveau contenu",
	"Txt Analysis: Overview dashboard": "Analyse de textes : tableau de bord d’ensemble",
	"Txt Analysis: Research Contents": "Analyse de textes : contenus de recherche",
	"Txt Analysis: Research Source dashboard view": "Analyse de textes : vue tableau des sources",
	"Txt Analysis: Research Sources": "Analyse de textes : sources de recherche",
	"Txt Analysis: Summary metrics report": "Analyse de textes : rapport des indicateurs",
	"Type": "Type",
	"Value": "Valeur",
	"Values": "Valeurs",
}
# fmt: on


def _load_extra_translations() -> tuple[dict[str, str], dict[str, str]]:
	import importlib.util

	spec = importlib.util.spec_from_file_location(
		"txt_analysis_extra_translations", HERE / "extra_translations.py"
	)
	mod = importlib.util.module_from_spec(spec)
	loader = spec.loader
	if loader is None:
		raise RuntimeError("Cannot load extra_translations.py")
	loader.exec_module(mod)
	return mod.EXTRA_AR, mod.EXTRA_FR


_EXTRA_AR, _EXTRA_FR = _load_extra_translations()
TR_AR = {**TR_AR, **_EXTRA_AR}
TR_FR = {**TR_FR, **_EXTRA_FR}


def main() -> None:
	if not KEYS_PATH.is_file():
		raise SystemExit(f"Missing keys file: {KEYS_PATH}")

	# Union: strings from `bench get-untranslated --app txt_analysis --all` plus any
	# legacy keys still present in TR_* (e.g. labels kept for CSV continuity).
	keys_from_file = [k.strip() for k in KEYS_PATH.read_text(encoding="utf-8").splitlines() if k.strip()]
	keys = sorted(set(keys_from_file) | set(TR_AR.keys()))
	missing_ar = [k for k in keys if k not in TR_AR]
	missing_fr = [k for k in keys if k not in TR_FR]
	if missing_ar:
		raise SystemExit(f"TR_AR missing {len(missing_ar)} keys, e.g. {missing_ar[:5]}")
	if missing_fr:
		raise SystemExit(f"TR_FR missing {len(missing_fr)} keys, e.g. {missing_fr[:5]}")

	with OUT_AR.open("w", newline="", encoding="utf-8") as f:
		w = csv.writer(f, lineterminator="\n")
		for k in keys:
			w.writerow([k, TR_AR[k]])

	with OUT_FR.open("w", newline="", encoding="utf-8") as f:
		w = csv.writer(f, lineterminator="\n")
		for k in keys:
			w.writerow([k, TR_FR[k]])

	print(f"Wrote {len(keys)} rows from {KEYS_PATH.name} → {OUT_AR.name}, {OUT_FR.name}")


if __name__ == "__main__":
	main()
