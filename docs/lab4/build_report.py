"""Rebuild diagrams and the report from the user's lab4.docx template."""
from pathlib import Path
import runpy
p=Path(__file__).resolve().parent
runpy.run_path(str(p/'figures/build_figures.py'),run_name='__main__')
runpy.run_path(str(p/'adapt_template.py'),run_name='__main__')
runpy.run_path(str(p/'finish_layout.py'),run_name='__main__')
