"""Streamlit Community Cloud entry point. Run with: streamlit run streamlit_app.py"""
from pathlib import Path
import runpy

PROJECT_ROOT = Path(__file__).resolve().parent
runpy.run_path(str(PROJECT_ROOT / "app" / "app.py"), run_name="__main__")
