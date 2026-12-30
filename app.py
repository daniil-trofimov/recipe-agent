import streamlit as st
from agent import run_agent

st.title("Recipe Agent")

goal = st.text_input("Enter ingredients (comma-separated):")

if st.button("Find recipe"):
    message, df = run_agent(goal)
    st.write(message)
    st.dataframe(df)

