import streamlit as st
from google import genai
import os

st.set_page_config(
    page_title="NextStep AI",
    page_icon="🎯",
    layout="wide"
)
# ---------- GEMINI AI CONNECTION ----------

@st.cache_resource
def get_gemini_client():
    api_key = st.secrets.get("GEMINI_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

client = get_gemini_client()

def ask_gemini(prompt):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"AI service error: {e}"

# ---------- CAREER DATABASE ----------
CAREERS = {
    "Data Engineer": {
        "skills": ["Python", "SQL", "Excel", "Data Analysis", "Cloud"],
        "interests": ["Data", "Technology", "Problem Solving"],
        "description": "Build data pipelines and systems that transform raw data into useful information.",
        "projects": ["Student Performance Dashboard", "Data Cleaning Pipeline", "Sales Analytics"],
        "courses": [
            ("Python", "https://www.kaggle.com/learn/python"),
            ("SQL", "https://www.kaggle.com/learn/intro-to-sql"),
            ("Pandas", "https://www.kaggle.com/learn/pandas")
        ]
    },
    "AI Engineer": {
        "skills": ["Python", "Machine Learning", "Statistics", "SQL"],
        "interests": ["AI", "Technology", "Problem Solving"],
        "description": "Build intelligent applications using AI and machine learning.",
        "projects": ["AI Chatbot", "Student Result Predictor", "Smart Recommendation System"],
        "courses": [
            ("Machine Learning", "https://www.kaggle.com/learn/intro-to-machine-learning"),
            ("Google ML", "https://developers.google.com/machine-learning"),
            ("Python", "https://www.kaggle.com/learn/python")
        ]
    },
    "Data Scientist": {
        "skills": ["Python", "Statistics", "SQL", "Data Analysis", "Machine Learning"],
        "interests": ["Data", "Research", "Problem Solving"],
        "description": "Discover patterns in data and use evidence to support decisions.",
        "projects": ["Customer Analysis", "House Price Prediction", "Student Data Analysis"],
        "courses": [
            ("Pandas", "https://www.kaggle.com/learn/pandas"),
            ("Data Visualization", "https://www.kaggle.com/learn/data-visualization"),
            ("Statistics", "https://www.khanacademy.org/math/statistics-probability")
        ]
    },
    "Web Developer": {
        "skills": ["HTML", "CSS", "JavaScript", "Python", "SQL"],
        "interests": ["Technology", "Design", "Problem Solving"],
        "description": "Design and develop modern websites and interactive applications.",
        "projects": ["Personal Portfolio", "Student Management System", "Learning Platform"],
        "courses": [
            ("HTML and CSS", "https://www.freecodecamp.org/learn/"),
            ("JavaScript", "https://developer.mozilla.org/en-US/docs/Web/JavaScript"),
            ("Web Development", "https://www.w3schools.com/")
        ]
    }
}

SKILLS = [
    "Python", "C Programming", "SQL", "Excel", "Data Analysis",
    "Statistics", "Machine Learning", "Cloud",
    "HTML", "CSS", "JavaScript"
]

INTERESTS = [
    "Data", "AI", "Technology", "Research",
    "Design", "Problem Solving"
]

ROADMAP = [
    ("Week 1", "Programming Basics", "Learn variables, data types and operators."),
    ("Week 2", "Conditions and Loops", "Practice if statements, loops and logic."),
    ("Week 3", "Python Functions", "Write reusable functions and solve problems."),
    ("Week 4", "Data Structures", "Learn lists, dictionaries and sets."),
    ("Week 5", "SQL Fundamentals", "Practice queries and database concepts."),
    ("Week 6", "Data Handling", "Explore files, Excel and Pandas."),
    ("Week 7", "Statistics", "Understand averages and basic probability."),
    ("Week 8", "Data Visualization", "Create charts and understand patterns."),
    ("Week 9", "Career Specialization", "Learn tools related to your selected career."),
    ("Week 10", "Mini Project", "Build a practical project."),
    ("Week 11", "Portfolio", "Document and publish your project."),
    ("Week 12", "Career Preparation", "Practice interviews and review your skills.")
]

PROJECTS = [
    ("Student Performance Analyzer", "Analyze marks and attendance.", "Beginner"),
    ("Personal Expense Tracker", "Track spending and monthly expenses.", "Beginner"),
    ("Career Recommendation System", "Match skills with career paths.", "Intermediate"),
    ("Real-Time Data Dashboard", "Display and analyze changing data.", "Advanced"),
    ("Customer Segmentation", "Discover patterns in customer data.", "Intermediate"),
    ("AI Prediction Application", "Create a basic machine learning model.", "Advanced")
]

# ---------- SESSION STATE ----------
if "profile" not in st.session_state:
    st.session_state.profile = None

if "completed" not in st.session_state:
    st.session_state.completed = []

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: #f4f7f7;
}
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #102b3f, #176b67);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 40px;
    font-weight: 800;
}
.hero p {
    color: #d7e9e7;
    font-size: 16px;
}
.metric {
    background: white;
    border: 1px solid #e2e9e9;
    border-radius: 14px;
    padding: 20px;
}
.metric h2 {
    color: #176b67;
    font-size: 30px;
}
.metric p {
    color: #65777d;
}
.panel {
    background: white;
    border: 1px solid #e2e9e9;
    padding: 22px;
    border-radius: 14px;
    margin-bottom: 15px;
}
.stButton button {
    border-radius: 9px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("# 🎯 NextStep AI")
    st.caption("YOUR CAREER DEVELOPMENT PARTNER")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Career Explorer",
            "Skill Analysis",
            "Learning Roadmap",
            "Project Lab",
            "Analytics"
        ]
    )

    st.divider()
    st.markdown("### Student Profile")

    old = st.session_state.profile or {}

    with st.form("profile_form"):
        name = st.text_input("Your name", value=old.get("name", ""))
        interests = st.multiselect(
            "Your interests",
            INTERESTS,
            default=old.get("interests", [])
        )
        skills = st.multiselect(
            "Skills you already know",
            SKILLS,
            default=old.get("skills", [])
        )
        save = st.form_submit_button("Save Profile", use_container_width=True)

    if save:
        if name.strip():
            st.session_state.profile = {
                "name": name.strip(),
                "interests": interests,
                "skills": skills
            }
            st.success("Profile saved!")
        else:
            st.warning("Please enter your name.")

    if st.button("Reset learning progress", use_container_width=True):
        st.session_state.completed = []
        st.success("Progress reset.")

# ---------- FUNCTIONS ----------
def recommendations(profile):
    result = []

    for career, data in CAREERS.items():
        matched = sum(s in data["skills"] for s in profile["skills"])
        interest = sum(i in data["interests"] for i in profile["interests"])

        total = len(data["skills"]) + len(data["interests"])
        score = round((matched + interest) / total * 100)

        result.append((career, score))

    return sorted(result, key=lambda x: x[1], reverse=True)


def need_profile():
    if not st.session_state.profile:
        st.warning("Create your profile using the sidebar to continue.")
        return False
    return True


# ---------- MAIN HEADER ----------
st.markdown("""
<div class="hero">
    <p>PERSONAL CAREER DEVELOPMENT PLATFORM</p>
    <h1>Build your next step.</h1>
    <p>Discover your strengths. Develop your skills. Shape your future.</p>
</div>
""", unsafe_allow_html=True)

# ---------- OVERVIEW ----------
if page == "Overview":

    if need_profile():
        p = st.session_state.profile
        matches = recommendations(p)
        progress = round(len(st.session_state.completed) / 12 * 100)

        st.subheader(f"Welcome, {p['name']} 👋")
        st.caption("Your personal career dashboard")

        a, b, c = st.columns(3)

        a.markdown(
            f'<div class="metric"><h2>{len(p["skills"])}</h2><p>Current Skills</p></div>',
            unsafe_allow_html=True
        )
        b.markdown(
            f'<div class="metric"><h2>{len(p["interests"])}</h2><p>Interests Selected</p></div>',
            unsafe_allow_html=True
        )
        c.markdown(
            f'<div class="metric"><h2>{progress}%</h2><p>Learning Progress</p></div>',
            unsafe_allow_html=True
        )

        st.markdown("### Your top career matches")

        for career, score in matches[:3]:
            st.markdown(f"**{career}**")
            st.progress(score / 100)
            st.caption(f"{score}% profile match")

        st.markdown("### Your next actions")
        st.info("Explore your career matches and complete your first roadmap task.")

# ---------- CAREER EXPLORER ----------
elif page == "Career Explorer":

    if need_profile():
        p = st.session_state.profile
        matches = recommendations(p)

        st.title("Career Explorer")
        st.write("Explore career paths based on your skills and interests.")

        for career, score in matches:
            data = CAREERS[career]

            with st.expander(f"{career}  |  {score}% match"):
                st.write(data["description"])
                st.markdown("**Important skills**")
                st.write(", ".join(data["skills"]))
                st.progress(score / 100)

                st.markdown("**Suggested projects**")
                for project in data["projects"]:
                    st.write("•", project)
        st.divider()
        st.subheader("✨ Gemini AI Career Advisor")
        st.write("Get personalised career guidance based on your profile.")

        if st.button("Generate my AI career advice"):
            prompt = f"""
            Act as a professional career counsellor.

            Student name: {p['name']}
            Interests: {p['interests']}
            Current skills: {p['skills']}
            Career matches: {matches[:3]}

            Provide:
            1. Best career path and why.
            2. Three skills to learn next.
            3. A practical 30-day learning plan.
            4. Two portfolio project ideas.
            5. One career preparation recommendation.

            Use clear, practical and personalised advice.
            """

            with st.spinner("Gemini is analysing your profile..."):
                advice = ask_gemini(prompt)

            st.markdown("### Your personalised career advice")
            st.markdown(advice)
        st.subheader("✨ Gemini AI Career Advisor")
        st.write("Get personalised career guidance based on your profile.")

        if st.button("Generate my AI career advice"):
            prompt = f"""
            Act as a professional career counsellor.

            Student name: {p['name']}
            Interests: {p['interests']}
            Current skills: {p['skills']}
            Career matches: {matches[:3]}

            Provide:
            1. Best career path and why.
            2. Three skills to learn next.
            3. A practical 30-day learning plan.
            4. Two portfolio project ideas.
            5. One career preparation recommendation.

            Use clear, practical and personalised advice.
            """

            with st.spinner("Gemini is analysing your profile..."):
                advice = ask_gemini(prompt)

            st.markdown("### Your personalised career advice")
            st.markdown(advice)
# ---------- SKILL ANALYSIS ----------
elif page == "Skill Analysis":

    if need_profile():
        p = st.session_state.profile
        matches = recommendations(p)

        selected = st.selectbox(
            "Choose your target career",
            list(CAREERS.keys())
        )

        required = CAREERS[selected]["skills"]
        known = p["skills"]

        matched = [s for s in required if s in known]
        missing = [s for s in required if s not in known]

        percentage = round(len(matched) / len(required) * 100)

        st.title("Skill Gap Analysis")
        st.caption(f"Your selected career: {selected}")

        st.metric("Current skill match", f"{percentage}%")
        st.progress(percentage / 100)

        left, right = st.columns(2)

        with left:
            st.markdown("### Skills you have")
            if matched:
                for skill in matched:
                    st.success("✓ " + skill)
            else:
                st.info("No matching skills yet.")

        with right:
            st.markdown("### Skills to develop")
            if missing:
                for skill in missing:
                    st.warning("＋ " + skill)
            else:
                st.success("You have all listed skills!")

        st.info("Your skill match is a simple comparison of your selected skills with the career requirements. It is not a professional assessment.")

# ---------- LEARNING ROADMAP ----------
elif page == "Learning Roadmap":

    if need_profile():
        st.title("Your 12-Week Learning Roadmap")
        st.write("Build your knowledge through consistent weekly practice.")

        for index, (week, title, description) in enumerate(ROADMAP):
            done = index in st.session_state.completed

            with st.container(border=True):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(f"**{week} — {title}**")
                    st.write(description)

                with col2:
                    if done:
                        st.success("Completed")
                    else:
                        if st.button("Complete", key=f"task_{index}"):
                            st.session_state.completed.append(index)
                            st.rerun()

        st.markdown("### Overall progress")
        percentage = len(st.session_state.completed) / 12
        st.progress(percentage)
        st.write(f"{len(st.session_state.completed)} of 12 weeks completed")

# ---------- PROJECT LAB ----------
elif page == "Project Lab":

    st.title("Project Lab")
    st.write("Turn your knowledge into practical experience.")

    level = st.selectbox(
        "Filter by difficulty",
        ["All", "Beginner", "Intermediate", "Advanced"]
    )

    for title, description, difficulty in PROJECTS:
        if level == "All" or level == difficulty:
            with st.container(border=True):
                st.markdown(f"### {title}")
                st.write(description)
                st.caption(f"Difficulty: {difficulty}")

    if need_profile():
        p = st.session_state.profile
        matches = recommendations(p)
        top_career = matches[0][0]

        st.markdown("### Career-based project suggestions")
        st.info(f"Your strongest current match is **{top_career}**.")

        for project in CAREERS[top_career]["projects"]:
            st.write("•", project)

# ---------- ANALYTICS ----------
elif page == "Analytics":

    if need_profile():
        p = st.session_state.profile
        matches = recommendations(p)

        st.title("Your Learning Analytics")
        st.caption("A snapshot of your career preparation.")

        progress = round(len(st.session_state.completed) / 12 * 100)

        a, b, c = st.columns(3)

        a.metric("Skills Selected", len(p["skills"]))
        b.metric("Roadmap Completed", f"{progress}%")
        c.metric("Career Paths", len(CAREERS))

        st.markdown("### Career match comparison")

        chart_data = {
            career: score for career, score in matches
        }

        st.bar_chart(chart_data)

        st.markdown("### Learning progress")
        st.progress(progress / 100)
        st.write(f"{len(st.session_state.completed)} of 12 learning stages completed")

        st.markdown("### Profile summary")
        st.write("**Name:**", p["name"])
        st.write("**Interests:**", ", ".join(p["interests"]) or "Not selected")
        st.write("**Skills:**", ", ".join(p["skills"]) or "Not selected")

# ---------- FOOTER ----------
st.divider()
st.caption("NEXTSTEP AI  |  Discover. Learn. Build. Grow.")
st.caption("Career matches are guidance based on selected profile information, not guaranteed career predictions.")
