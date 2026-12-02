# Student Stress Check

A Streamlit application for a 15-item student stress self-check and survey-based campus insights.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy to Streamlit Community Cloud

1. Extract this project ZIP.
2. Upload the **contents** of this folder to the root of a GitHub repository (so `streamlit_app.py`, `requirements.txt`, `app/`, `src/`, `data/`, and `models/` are at repository root).
3. In Streamlit Community Cloud, create a new app and select that repository and branch.
4. Set **Main file path** to `streamlit_app.py`.
5. Deploy.

All data files required by the app are included in `data/` and `models/`. Keep their relative folder structure unchanged. Do not upload `.venv`, caches, or secrets.

## Navigation

The top navigation contains **About**, **Campus Insights**, and **How It Works**. The Student Stress Check is started from the clickable tree on the landing page. The questionnaire and results remain on the hidden self-check route, and the Back to Main Dashboard buttons return to the tree landing page.

## Privacy and scope

The self-check compares responses with the included survey reference. It is not a clinical or psychological diagnosis. Responses are held in Streamlit session state while the session is active and are not written to the project's data files.
