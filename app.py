import streamlit as st
from pooh_assistant import PoohAssistant

pooh = PoohAssistant()

st.title(" POOH - My Learning Assistant")

user_input = st.text_input("Ask something from your materials:")

if st.button("Teach me"):
    if user_input:
        response = pooh.explain_story_style(user_input)
        st.write(response)

st.subheader("Tasks")

if st.button("Show tasks"):
    for t in pooh.tasks:
        st.write(t)