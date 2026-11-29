import streamlit as st

st.set_page_config(
    page_title="NextStep AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 NextStep AI")
st.subheader("Your AI Career Companion")

st.write("Discover your career. Identify skill gaps. Build your future.")

st.divider()

st.header("👨‍🎓 Student Profile")

name = st.text_input("Enter your name")

year = st.selectbox(
    "Academic Year",
    ["First Year", "Second Year", "Third Year", "Final Year"]
)

skills = st.multiselect(
    "Your Skills",
    ["Python", "C", "Java", "SQL", "Excel", "HTML", "CSS"]
)

career = st.selectbox(
    "Choose Your Career Goal",
    ["Data Engineer", "AI Engineer", "Data Scientist", "Web Developer"]
)

if st.button("Generate My Career Profile"):
    if name:
        st.success("Profile created successfully!")
        st.write("Name:", name)
        st.write("Year:", year)
        st.write("Skills:", skills)
        st.write("Career Goal:", career)
    else:
        st.warning("Please enter your name.")