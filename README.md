# Notebook Clean Copy

Create a reviewable copy of a Jupyter notebook with code cell outputs and execution counts cleared. Useful before sharing an example or comparing notebook source in Git.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -B clean_notebook.py sample.ipynb clean.ipynb

The sample's printed output disappears from the copy. Code, Markdown, and metadata stay in place. The destination must be a new file. Review the source and metadata separately before sharing sensitive notebooks.

Run tests with `python -B -m unittest -v`.
