# Copyright (c) 2026, Txt Analysis and contributors

"""Run static i18n verification (see translations/verify_translations.py)."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


class TestI18nVerify(unittest.TestCase):
	def test_verify_translations_script_passes(self):
		root = Path(__file__).resolve().parents[1]
		script = root / "translations" / "verify_translations.py"
		spec = importlib.util.spec_from_file_location("verify_translations", script)
		mod = importlib.util.module_from_spec(spec)
		assert spec.loader is not None
		spec.loader.exec_module(mod)
		self.assertEqual(mod.main(), 0)
