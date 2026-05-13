#app.py
import streamlit as st

from pooh_assistant import PoohAssistant

pooh = PoohAssistant()

st.title(" POOH - Personal AI Learning Assistant")

question = st.text_input("Ask something from your materials")

if st.button("Teach Me"):

    response = pooh.teach(question)

    st.write(response)

st.subheader("Recent Learning Memory")

if st.button("Show Memory"):

    memories = pooh.memory_agent.get_recent()

    for m in memories:

        st.write("Question:", m["user"])

        st.write("Response:", m["response"])

        st.divider()