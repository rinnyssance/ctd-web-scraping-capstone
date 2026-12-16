"""Verify database reproduction and dashboard behavior without changing project data."""
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


class CapstoneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.project = Path(cls.temp.name)
        for name in ("microscopy_raw.csv", "clean_data.py", "database.py", "dashboard.py"):
            shutil.copy2(ROOT / name, cls.project / name)
        for name in ("clean_data.py", "database.py"):
            subprocess.run(
                [sys.executable, name], cwd=cls.project, check=True,
                capture_output=True, text=True,
            )
        cls.cleaned = pd.read_csv(cls.project / "microscopy_cleaned.csv")

    def app(self):
        return AppTest.from_file(str(self.project / "dashboard.py")).run(timeout=30)

    def test_database_reproduces_cleaned_snapshot_and_repeat_import(self):
        pd.testing.assert_frame_equal(
            self.cleaned, pd.read_csv(ROOT / "microscopy_cleaned.csv"),
        )
        for _ in range(2):
            subprocess.run(
                [sys.executable, "database.py"], cwd=self.project, check=True,
                capture_output=True, text=True,
            )
            with sqlite3.connect(self.project / "microscopy.db") as conn:
                stored = pd.read_sql_query("SELECT * FROM microscopy_datasets", conn)
                self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            pd.testing.assert_frame_equal(stored, self.cleaned)
        self.assertEqual(len(stored), 217)
        self.assertEqual(stored.study_id.nunique(), 217)

    def test_filter_updates_all_three_charts(self):
        app = self.app()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.title[0].value, "Microscopy Resource Explorer")
        self.assertEqual(app.metric[0].value, "217")
        charts = (app.get("vega_lite_chart") or app.get("arrow_vega_lite_chart"))
        self.assertEqual(len(charts), 3)
        # Compare actual chart data, rather than chart IDs or headings.
        before = [
            tuple(dataset.data.data for dataset in chart.proto.datasets)
            for chart in charts
        ]
        self.assertTrue(all(before), "Each chart must contain a dataset")
        app.selectbox[0].select("Multiple time points (T > 1)").run(timeout=30)
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[0].value, "41")
        self.assertTrue((app.dataframe[0].value.dimension_t > 1).all())
        charts = (app.get("vega_lite_chart") or app.get("arrow_vega_lite_chart"))
        self.assertEqual(len(charts), 3)
        after = [
            tuple(dataset.data.data for dataset in chart.proto.datasets)
            for chart in charts
        ]
        for original, changed in zip(before, after):
            self.assertNotEqual(original, changed)
        app.selectbox[0].select("Single time point (T = 1)").run(timeout=30)
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[0].value, "176")
        self.assertTrue((app.dataframe[0].value.dimension_t == 1).all())
        app.selectbox[0].select("All datasets").run(timeout=30)
        self.assertEqual(app.metric[0].value, "217")

    def test_missing_database_has_actionable_instructions(self):
        missing = self.project / "missing"
        missing.mkdir(exist_ok=True)
        shutil.copy2(self.project / "dashboard.py", missing / "dashboard.py")
        app = AppTest.from_file(str(missing / "dashboard.py")).run(timeout=30)
        self.assertEqual(len(app.exception), 0)
        self.assertIn("python database.py", app.error[0].value)
        self.assertFalse((missing / "microscopy.db").exists())

    def test_dashboard_uses_database_without_csv_files(self):
        isolated = self.project / "database_only"
        isolated.mkdir(exist_ok=True)
        for name in ("dashboard.py", "microscopy.db"):
            shutil.copy2(self.project / name, isolated / name)
        app = AppTest.from_file(str(isolated / "dashboard.py")).run(timeout=30)
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[0].value, "217")
        self.assertEqual(len((app.get("vega_lite_chart") or app.get("arrow_vega_lite_chart"))), 3)


if __name__ == "__main__":
    unittest.main()
