import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FILE = "feedback.csv"

st.title("🔐 Programmer Dashboard")

with st.form("auth_form"):
    password = st.text_input("Enter password:", type="password")
    confirm = st.form_submit_button("Confirm")

if confirm:
    if password == "admin123":  # Replace with secure password or use st.secrets
        if os.path.exists(DATA_FILE):
            df = pd.read_csv(DATA_FILE)
            st.write("### Feedback Summary")

            for col in ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9"]:
                st.write(f"#### {col} Distribution")
                counts = df[col].value_counts()
                fig, ax = plt.subplots()
                ax.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=90)
                ax.set_title(f"{col} Responses")
                st.pyplot(fig)

            st.write("### Suggestions")
            for suggestion in df["Suggestions"].dropna():
                st.markdown(f"- {suggestion}")
        else:
            st.warning("No feedback data found.")
    else:
        st.error("Incorrect password. Access denied.")
