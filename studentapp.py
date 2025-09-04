import streamlit as st
import pandas as pd
import os

DATA_FILE = "feedback.csv"

# Initialize storage
if not os.path.exists(DATA_FILE):
    pd.DataFrame(columns=[
        "Name", "Email", "Course", "Section",
        "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Suggestions"
    ]).to_csv(DATA_FILE, index=False)

st.title("📋 Student Feedback Form")

# Multi-step form using session state
if "form_stage" not in st.session_state:
    st.session_state.form_stage = "info"

if st.session_state.form_stage == "info":
    with st.form("student_info"):
        name = st.text_input("Your Name")
        email = st.text_input("Email ID")
        course = st.text_input("Course Taken")
        section = st.text_input("Section")
        next_btn = st.form_submit_button("Next")

    if next_btn and name and email and course and section:
        st.session_state.name = name
        st.session_state.email = email
        st.session_state.course = course
        st.session_state.section = section
        st.session_state.form_stage = "feedback"

elif st.session_state.form_stage == "feedback":
    with st.form("feedback_form"):
        q1 = st.radio("How was the lecture?", ["Excellent", "Good", "Average", "Poor"])
        q2 = st.radio("Was the material helpful?", ["Yes", "Somewhat", "No"])
        q3 = st.radio("Was the pace of the class appropriate?", ["Too Fast", "Just Right", "Too Slow"])
        q4 = st.radio("Did the instructor encourage participation?", ["Yes", "No", "Not Sure"])
        q5 = st.radio("Rate the overall learning experience:", ["Excellent", "Good", "Fair", "Poor"])
        q6 = st.radio("Was the classroom environment conducive to learning?", ["Yes", "No", "Somewhat"])
        q7 = st.radio("Were the examples used in class relevant and clear?", ["Yes", "No", "Somewhat"])
        q8 = st.radio("Did the session start and end on time?", ["Always", "Sometimes", "Rarely", "Never"])
        q9 = st.radio("Would you recommend this course to others?", ["Definitely", "Maybe", "No"])
        suggestion = st.text_area("Any suggestions you'd like to share?")
        submit_btn = st.form_submit_button("Submit")

    if submit_btn:
        new_data = pd.DataFrame([[
            st.session_state.name,
            st.session_state.email,
            st.session_state.course,
            st.session_state.section,
            q1, q2, q3, q4, q5, q6, q7, q8, q9,
            suggestion
        ]], columns=[
            "Name", "Email", "Course", "Section",
            "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Suggestions"
        ])
        new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
        st.success("Thank you for your feedback!")
        st.session_state.form_stage = "info"





