"""Student Stress Check: entry point. Sets up the look, the top navigation bar and the page router.

Run from the project root:  streamlit run app/app.py
"""
import sys

from pathlib import Path

import streamlit as st

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))  # project root, for `src`
sys.path.append(str(HERE))         # app folder, for `ui`

st.set_page_config(
    page_title="Student Stress Check", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed"
)

from ui import inject_css, render_particles, render_topnav  # noqa: E402

inject_css()
render_particles()

pages = [
    st.Page(str(HERE / "views" / "self_check.py"), title="Student Stress Check", default=True),
    st.Page(str(HERE / "views" / "insights.py"), title="Campus Insights"),
    st.Page(str(HERE / "views" / "about.py"), title="About"),
    st.Page(str(HERE / "views" / "how_it_works.py"), title="How It Works"),
]
# Keep the self-check route hidden from the top navigation: the tree is its entry point.
navigation = st.navigation(pages, position="hidden")
visible_nav = [pages[2], pages[1], pages[3]]  # About, Campus Insights, How It Works
render_topnav(visible_nav, navigation)

navigation.run()
