import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from clean_notebook import clean


class NotebookTests(unittest.TestCase):
    def test_clears_code_outputs(self):
        markdown = {"cell_type": "markdown", "source": ["hello"]}
        code = {"cell_type": "code", "source": ["print(1)"], "outputs": [{}], "execution_count": 1}
        self.assertEqual(clean({"nbformat": 4, "cells": [markdown, code]})["cells"], [
            markdown, {"cell_type": "code", "source": ["print(1)"], "outputs": [], "execution_count": None},
        ])

    def test_rejects_invalid_cells(self):
        with self.assertRaises(ValueError):
            clean({"nbformat": 4, "cells": [None]})

    def test_does_not_overwrite_destination(self):
        root = Path(__file__).parent
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / "existing.ipynb"
            destination.write_text("keep")
            run = subprocess.run([sys.executable, "-B", str(root / "clean_notebook.py"),
                                  str(root / "sample.ipynb"), str(destination)], capture_output=True)
            self.assertEqual(run.returncode, 2)
            self.assertEqual(destination.read_text(), "keep")
