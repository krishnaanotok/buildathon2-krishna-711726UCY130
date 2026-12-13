"""
🔴 HARD · Exercise S3: Counter with reset
Task: two buttons, +1 and Reset. The count must NOT reset by itself when you click.

1. Copy the code from 03-PRACTICE.md, Exercise S3, below this box, and read "How it works".
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s3_counter.py
3. "Your turn": add the -1 button from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Put the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("🔢 Counter")

if "count" not in st.session_state:
    st.session_state.count = 0

a, b, reset = st.columns(3)

if a.button("+1"):
    st.session_state.count += 1

if b.button("-1") and st.session_state.count > 0:
    st.session_state.count -= 1

if reset.button("Reset"):
    st.session_state.count = 0

st.markdown(
    f"<h1 style='text-align: center; font-size: 100px;'>{st.session_state.count}</h1>",
    unsafe_allow_html=True
)