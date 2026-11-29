import streamlit as st

st.set_page_config(
    page_title="NextStep AI",
    page_icon="🚀",
    layout="wide"
)

# ---------- CAREER DATA ----------
CAREERS = {
    "Data Engineer": {
        "skills": ["Python", "SQL", "Excel", "Data Structures", "ETL", "Cloud"],
        "projects": [
            "Student Performance Analytics",
            "Real-Time Data Pipeline",
            "Sales Data Warehouse"
        ],
        "courses": [
            ("Python for Everybody", "https://www.py4e.com/"),
            ("SQL Tutorial", "https://www.w3schools.com/sql/"),
            ("Google Cloud Learning", "https://cloud.google.com/learn")
        ]
    },
    "AI Engineer": {
        "skills": ["Python", "Mathematics", "Machine Learning", "Deep Learning", "SQL"],
        "projects": [
            "AI Chatbot",
            "Image Classification System",
            "Smart Recommendation Engine"
        ],
        "courses": [
            ("Python for Everybody", "https://www.py4e.com/"),
            ("Kaggle Learn", "https://www.kaggle.com/learn"),
            ("Google Machine Learning", "https://developers.google.com/machine-learning")
        ]
    },
    "Data Scientist": {
        "skills": ["Python", "SQL", "Statistics", "Excel", "Machine Learning", "Data Visualization"],
        "projects": [
            "Student Result Prediction",
            "Customer Behaviour Analysis",
            "House Price Prediction"
        ],
        "courses": [
            ("Kaggle Learn", "https://www.kaggle.com/learn"),
            ("SQL Tutorial", "https://www.w3schools.com/sql/"),
            ("Statistics Course", "https://www.khanacademy.org/math/statistics-probability")
        ]
    },
    "Web Developer": {
        "skills": ["HTML", "CSS", "JavaScript", "Python", "SQL", "Git"],
        "projects": [
            "Personal Portfolio Website",
            "Student Management System",
            "Online Learning Platform"
        ],
        "courses": [
            ("freeCodeCamp", "https://www.freecodecamp.org/"),
            ("W3Schools", "https://www.w3schools.com/"),
            ("GitHub Skills", "https://skills.github.com/")
        ]
    }
}
# ---------- SMART CAREER RECOMMENDATION ----------

def recommend_careers(interests, skills):
    career_scores = {
        "Data Engineer": {
            "keywords": ["Data", "Coding", "Technology"],
            "skills": ["Python", "SQL", "Excel", "Java"]
        },
        "AI Engineer": {
            "keywords": ["Artificial Intelligence", "Coding", "Technology"],
            "skills": ["Python", "Java", "Machine Learning"]
        },
        "Data Scientist": {
            "keywords": ["Data", "Artificial Intelligence", "Business"],
            "skills": ["Python", "SQL", "Excel", "Statistics"]
        },
        "Web Developer": {
            "keywords": ["Web Development", "Coding", "Technology"],
            "skills": ["HTML", "CSS", "JavaScript", "Python"]
        }
    }

    results = []

    for career, requirements in career_scores.items():
        interest_match = sum(
            1 for item in interests
            if item in requirements["keywords"]
        )

        skill_match = sum(
            1 for item in skills
            if item in requirements["skills"]
        )

        score = interest_match * 2 + skill_match

        results.append((career, score))

    results.sort(key=lambda item: item[1], reverse=True)

    return results
# ---------- SESSION STATE ----------
if "profile" not in st.session_state:
    st.session_state.profile = None

if "completed" not in st.session_state:
    st.session_state.completed = []

# ---------- HEADER ----------
st.title("🚀 NextStep AI")
st.subheader("Your Personal AI Career Companion")
st.write(
    "Discover your career path, identify skill gaps, "
    "follow a learning roadmap and track your progress."
)

st.divider()

# ---------- PROFILE ----------
st.header("👨‍🎓 Create Your Student Profile")

with st.form("profile_form"):
    name = st.text_input("Your Name")
    education = st.selectbox(
        "Education",
        ["B.E. / B.Tech", "B.Sc", "BCA", "MCA", "Other"]
    )
    year = st.selectbox(
        "Academic Year",
        ["First Year", "Second Year", "Third Year", "Final Year"]
    )
    interests = st.multiselect(
        "Your Interests",
        ["Artificial Intelligence", "Data", "Coding",
         "Technology", "Business", "Web Development"]
    )
    skills = st.multiselect(
        "Your Current Skills",
        ["Python", "C", "Java", "SQL", "Excel", "HTML",
         "CSS", "JavaScript", "Statistics", "Git",
         "Machine Learning", "Data Structures"]
    )
    career = st.selectbox(
        "Your Target Career",
        list(CAREERS.keys())
    )

    submitted = st.form_submit_button("✨ Generate My Career Plan")

    if submitted:
        if name.strip():
            st.session_state.profile = {
                "name": name.strip(),
                "education": education,
                "year": year,
                "interests": interests,
                "skills": skills,
                "career": career
            }
            st.session_state.completed = []
        else:
            st.warning("Please enter your name.")

# ---------- CAREER ANALYSIS ----------
if st.session_state.profile:
    p = st.session_state.profile
    career_data = CAREERS[p["career"]]

    required = career_data["skills"]
    known = p["skills"]
    missing = [s for s in required if s not in known]
    matched = [s for s in required if s in known]

    score = round((len(matched) / len(required)) * 100)

    st.divider()
    st.header("📊 Your Career Dashboard")

    st.success(f"Welcome, {p['name']}! Your career plan is ready.")

    c1, c2, c3 = st.columns(3)
    c1.metric("Target Career", p["career"])
    c2.metric("Skill Match", f"{score}%")
    c3.metric("Skills to Learn", len(missing))

    st.progress(score / 100)

    # ---------- CAREER RECOMMENDATION ----------
    st.header("🎯 Career Recommendation")
    st.write(
        f"Based on your selected interests, current skills "
        f"and career goal, your target path is **{p['career']}**."
    )
    st.write("**Your profile:**")
    st.write(f"- Education: {p['education']}")
    st.write(f"- Academic year: {p['year']}")
    st.write(f"- Interests: {', '.join(p['interests']) if p['interests'] else 'Not specified'}")

    # ---------- SKILL GAP ----------
    st.header("🔍 Skill Gap Analysis")

    left, right = st.columns(2)

    with left:
        st.subheader("✅ Skills You Have")
        if matched:
            for skill in matched:
                st.write(f"✅ {skill}")
        else:
            st.info("Start learning your first required skill!")

    with right:
        st.subheader("📚 Skills You Need")
        if missing:
            for skill in missing:
                st.write(f"📌 {skill}")
        else:
            st.success("You have all the listed skills!")

    st.caption(
        "Skill match is calculated from your selected skills "
        "compared with the target career's skill requirements."
    )

    # ---------- LEARNING ROADMAP ----------
    st.divider()
    st.header("🗺️ Personalised Learning Roadmap")

    roadmap = [
        ("Phase 1: Foundations", "Learn programming basics and problem solving."),
        ("Phase 2: Core Skills", "Build knowledge of SQL, data and your career-specific tools."),
        ("Phase 3: Practical Learning", "Practise using real datasets and hands-on exercises."),
        ("Phase 4: Projects", "Build projects and upload them to GitHub."),
        ("Phase 5: Career Preparation", "Prepare your resume, portfolio and interview skills.")
    ]

    for title, description in roadmap:
        st.markdown(f"**{title}**")
        st.write(description)

    # ---------- FREE COURSES ----------
    st.header("🎓 Free Learning Resources")

    for title, url in career_data["courses"]:
        st.markdown(f"- [{title}]({url})")

    # ---------- PROJECT RECOMMENDATIONS ----------
    st.divider()
    st.header("💡 Recommended Projects")

    for i, project in enumerate(career_data["projects"], 1):
        st.write(f"**{i}. {project}**")

    # ---------- PROGRESS TRACKER ----------
    st.divider()
    st.header("📈 Your Learning Progress")

    tasks = [
        "Complete programming fundamentals",
        "Learn SQL basics",
        "Practise core career skills",
        "Complete one mini project",
        "Upload a project to GitHub",
        "Prepare a professional resume"
    ]

    for task in tasks:
        checked = task in st.session_state.completed
        if st.checkbox(task, value=checked, key=task):
            if task not in st.session_state.completed:
                st.session_state.completed.append(task)
        elif task in st.session_state.completed:
            st.session_state.completed.remove(task)

    total = len(tasks)
    done = len(st.session_state.completed)
    progress = done / total

    st.progress(progress)
    st.metric("Tasks Completed", f"{done}/{total}")

    if done == total:
        st.balloons()
        st.success("Amazing! You completed your learning checklist.")

    st.divider()
    st.caption("NextStep AI | Build Skills. Build Projects. Build Your Future.")

else:
    st.info("👆 Complete your student profile above to generate your career plan.")
    st.markdown("""
    ### What NextStep AI offers
    - 🎯 Career recommendations
    - 🔍 Skill gap analysis
    - 🗺️ Personalised learning roadmap
    - 🎓 Free learning resources
    - 💡 Project recommendations
    - 📈 Learning progress tracking
    """)
   # ---------- ADVANCED ANALYTICS DASHBOARD ----------

st.divider()
st.header("📊 Learning Analytics")
st.caption("Understand your progress and plan your next move.")

# Calculate analytics
total_tasks = len(tasks)
completed_tasks = len(st.session_state.completed)
pending_tasks = total_tasks - completed_tasks

completion_rate = (
    completed_tasks / total_tasks * 100
    if total_tasks > 0 else 0
)

# Summary cards
a1, a2, a3, a4 = st.columns(4)

a1.metric("Total Milestones", total_tasks)
a2.metric("Completed", completed_tasks)
a3.metric("Remaining", pending_tasks)
a4.metric("Completion Rate", f"{completion_rate:.0f}%")

# Progress visualisation
st.subheader("Your Learning Journey")
st.progress(completion_rate / 100)

# Task breakdown chart
import pandas as pd

progress_data = pd.DataFrame({
    "Status": ["Completed", "Remaining"],
    "Tasks": [completed_tasks, pending_tasks]
})

st.bar_chart(
    progress_data,
    x="Status",
    y="Tasks",
    color="#258C83"
)

# Career readiness analysis
st.subheader("Career Readiness Analysis")

readiness_data = pd.DataFrame({
    "Category": [
        "Current Skills",
        "Skill Gap",
        "Learning Progress"
    ],
    "Percentage": [
        score,
        100 - score,
        completion_rate
    ]
})

st.bar_chart(
    readiness_data,
    x="Category",
    y="Percentage",
    color="#365D91"
)

# Personalised insights
st.subheader("Your Insights")

if completion_rate == 100:
    st.success("You have completed all your learning milestones!")
elif completion_rate >= 50:
    st.info("Good progress! Continue building practical projects.")
else:
    st.info("Start with one learning milestone today. Small steps create progress.")

if missing:
    st.warning(
        "Your next skill priority: " + ", ".join(missing[:3])
    )
else:
    st.success("You have matched all listed career skills!")

st.caption(
    "Analytics are calculated from your current profile and "
    "learning checklist. They are not predictions of employment."
)
