"""How It Works: a short guide to the Student Stress Check."""
import streamlit as st
from ui import card_head

st.markdown(
    '<h1 class="ssc-h1">How It Works</h1>'
    '<p class="ssc-lead">A simple four-step guide to completing your Student Stress Check and understanding the results.</p>',
    unsafe_allow_html=True,
)

steps = [
    ("looks_one", "Start", "On the main dashboard, select the tree illustration. It opens the Student Stress Check questionnaire."),
    ("edit_note", "Answer", "Respond to all 15 statements using Never, Rarely, Sometimes, Often, or Always. Choose the answer that best reflects your experience."),
    ("insights", "Review", "After all statements are answered, review your closest survey stress-group match and your scores across the four areas."),
    ("spa", "Reflect", "Use the information as a starting point for reflection. If you would like support, consider speaking with your campus guidance office or someone you trust."),
]
for index, (symbol, title, description) in enumerate(steps, start=1):
    with st.container(key=f"card_step_{index}"):
        st.markdown(
            '<div class="ssc-card-head"><span class="ssc-icon-circle">'
            f'<span class="material-symbols-outlined">{symbol}</span></span>'
            f'<div><p class="ssc-label-sm">STEP {index:02d}</p><p class="ssc-headline-md">{title}</p></div></div>',
            unsafe_allow_html=True,
        )
        st.write(description)

with st.container(key="card_how_note"):
    st.markdown(card_head("info", "A note about your results", warm=True), unsafe_allow_html=True)
    st.write(
        "This tool is a reflection and comparison aid based on responses from one university survey. "
        "It is not a medical, clinical, or psychological diagnosis, and it cannot determine whether "
        "you need professional support. Your answers are used during the current app session and are "
        "not saved by this application."
    )
