#app.py

import streamlit as st

from graph.workflow import graph

st.title("POOH - Agentic AI Assistant")

user_input = st.text_input("Talk with POOH")

if st.button("Send"):

    mode = st.selectbox(
        "Learning Mode",
        ["story", "simple"]
    )

    result = graph.invoke({
        "user_input": user_input,
        "mode": mode
    })

    st.write(result["response"])

