import streamlit as st
import pandas as pd
from recommendation import TalentRecommender

# =======================
# Load instructor images
# =======================
try:
    from Instructors import instructor_image_urls
except ImportError:
    instructor_image_urls = {}

# =======================
# Load datasets & model
# =======================
recommender = TalentRecommender("CleanedDataTalentMap.csv")
roadmaps_df = pd.read_csv("interested.csv")
skills_df = pd.read_csv("skills_roadmap.csv")

# =======================
# Streamlit config
# =======================
st.set_page_config(page_title="TalentMap: Career Finder", layout="wide")

if 'page' not in st.session_state:
    st.session_state.page = 'input'

# ======================================================
# INPUT PAGE
# ======================================================
if st.session_state.page == 'input':
    st.title("🎓 TalentMap: Future Path Finder")
    st.write("Enter your scores to discover your Top 3 Global & Local mentors.")

    with st.form("assessment_form"):
        st.markdown("### 📚 Academic Grades (0-100)")
        g1, g2, g3, g4, g5 = st.columns(5)
        math = g1.number_input("Math", 0, 100, 95)
        phys = g2.number_input("Physics", 0, 100, 90)
        bio = g3.number_input("Biology", 0, 100, 60)
        eng = g4.number_input("English", 0, 100, 85)
        comp = g5.number_input("Computer Science", 0, 100, 100)

        st.markdown("### 🔍 Specific Interests (0-10)")
        i1, i2, i3 = st.columns(3)
        prog = i1.slider("Programming", 0, 10, 9)
        ai = i2.slider("Artificial Intelligence", 0, 10, 10)
        bus = i3.slider("Business & Management", 0, 10, 3)
        lang = i1.slider("Languages", 0, 10, 4)
        arts = i2.slider("Arts & Design", 0, 10, 2)
        soc = i3.slider("Social Sciences", 0, 10, 3)
        env = i1.slider("Environmental Science", 0, 10, 2)
        law = i2.slider("Law & Policy", 0, 10, 1)
        res_s = i3.slider("Scientific Research", 0, 10, 10)

        st.markdown("### 🧠 Key Skills (0-10)")
        s1, s2, s3, s4 = st.columns(4)
        prob = s1.slider("Problem Solving", 0, 10, 9)
        logic = s2.slider("Logical Thinking", 0, 10, 10)
        comm = s3.slider("Communication", 0, 10, 7)
        creat = s4.slider("Creativity", 0, 10, 6)

        if st.form_submit_button("Generate My Recommendations ✨"):
            user_input_list = [
                math, phys, bio, eng, comp,
                prog, ai, bus, lang, arts, soc, env, law, res_s,
                prob, logic, comm, creat
            ]

            st.session_state.g_top, st.session_state.e_top = (
                recommender.get_top_recommendations(user_input_list)
            )
            st.session_state.page = 'result'
            st.rerun()

# ======================================================
# RESULT PAGE
# ======================================================
elif st.session_state.page == 'result':
    st.title("🎯 Your Top Recommendations")
    st.markdown("---")

    col_glob, col_egy = st.columns(2)

    with col_glob:
        st.subheader("🌎 Top Global Recommendations")
        for _, row in st.session_state.g_top.iterrows():
            name = row['recommended_instructor'].replace('_', ' ')
            field = row['recommended_field'].replace('_', ' ')
            with st.expander(f"⭐ {name} | {field}"):
                img = instructor_image_urls.get(row['recommended_instructor'], "None.png")
                st.image(img, width=150)
                st.write(f"**University:** {row['recommended_university']}")
                st.write(f"**Match Confidence:** {round(row['similarity']*100, 1)}%")

    with col_egy:
        st.subheader("🇪🇬 Top Egyptian Recommendations")
        for _, row in st.session_state.e_top.iterrows():
            name = row['recommended_instructor'].replace('_', ' ')
            field = row['recommended_field'].replace('_', ' ')
            with st.expander(f"⭐ {name} | {field}"):
                img = instructor_image_urls.get(row['recommended_instructor'], "None.png")
                st.image(img, width=150)
                st.write(f"**University:** {row['recommended_university']}")
                st.write(f"**Match Confidence:** {round(row['similarity']*100, 1)}%")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ New Assessment"):
            st.session_state.page = 'input'
            st.rerun()

    with col2:
        if st.button("🗺️ Visit Roadmaps"):
            st.session_state.page = 'roadmaps'
            st.rerun()

# ======================================================
# ROADMAPS PAGE
# ======================================================
elif st.session_state.page == 'roadmaps':
    st.title("🛣️ Career Roadmaps Explorer")
    st.write("Explore learning roadmaps based on different interests")

    interests = roadmaps_df['Interest'].unique().tolist()
    selected_interest = st.selectbox("🎯 Choose an Interest", interests)

    roadmap = roadmaps_df[roadmaps_df['Interest'] == selected_interest].iloc[0]

    st.markdown("---")
    st.subheader(f"📌 {selected_interest} Roadmap")

    st.write(f"**Career Paths:** {roadmap['Career_Paths']}")
    st.write(f"**Core Skills:** {roadmap['Core_Skills']}")
    st.write(f"**Tools & Resources:** {roadmap['Tools_Resources']}")
    st.write(f"**Recommended Courses:** {roadmap['Recommended_Courses']}")
    st.write(f"**Learning Duration:** {roadmap['Learning_Duration_Months']} months")
    st.write(f"**Difficulty Level:** {roadmap['Difficulty_Level']}")
    st.write(f"**Capstone Project:** {roadmap['Capstone_Project']}")

    st.markdown("---")
    if st.button("🚀 If you want to improve any skill click here"):
        st.session_state.page = 'skills'
        st.rerun()

    if st.button("⬅️ Back to Recommendations"):
        st.session_state.page = 'result'
        st.rerun()

# ======================================================
# SKILLS PAGE
# ======================================================
elif st.session_state.page == 'skills':
    st.title("🧠 Skill Improvement Center")
    st.write("Select a skill to see how you can improve it step by step")

    skill = st.selectbox(
        "🎯 Choose Skill",
        skills_df['Skill'].unique().tolist()
    )

    level = st.radio("📊 Your Level", ["Beginner", "Advanced"])

    skill_data = skills_df[
        (skills_df['Skill'] == skill) &
        (skills_df['Skill_Level'] == level)
    ].iloc[0]

    st.markdown("---")
    st.subheader(f"📌 How to Improve {skill}")

    st.write(f"**Why this skill matters:** {skill_data['Why_Important']}")
    st.write(f"**How to improve:** {skill_data['How_To_Improve']}")
    st.write(f"**Daily exercises:** {skill_data['Daily_Exercises']}")
    st.write(f"**Tools & Resources:** {skill_data['Tools_Resources']}")
    st.write(f"**Recommended Courses:** {skill_data['Recommended_Courses']}")
    st.write(f"**Estimated Duration:** {skill_data['Practice_Duration_Weeks']} weeks")
    st.write(f"**Real World Project:** {skill_data['Real_World_Project']}")

    st.markdown("---")
    if st.button("⬅️ Back to Roadmaps"):
        st.session_state.page = 'roadmaps'
        st.rerun()
