import streamlit as st

from Ai import (
    doubt_solver,
    Quiz_generator,
    notesmaker,Practice_paper,
    Study_plan,analysis
)

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")

feature = st.sidebar.selectbox(
    "Choose Feature",
    (
        "Doubt Solver",
        "Quiz Generator",
        "Notes Generator",
        "Practice Paper Generator",
        "Study Plan Generator"
    )
)

# -------------------- Doubt Solver --------------------

if feature == "Doubt Solver":

    st.header("🤖 Doubt Solver")

    question = st.text_area(
        "Ask your doubt"
    )

    if st.button("Solve Doubt"):

        if question:

            with st.spinner("Thinking..."):

                answer = doubt_solver(question)

            st.markdown(answer)

        else:
            st.warning("Please enter a question.")

# -------------------- Quiz Generator --------------------

elif feature == "Quiz Generator":

    st.header("📝 Quiz Generator")

    topic = st.text_input("Topic")

    difficulty = st.selectbox(
        "Difficulty",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

    number = st.number_input(
        "Number of Questions",
        min_value=1,
        max_value=20,
        value=5
    )

    question_type = st.selectbox(
        "Question Type",
        [
            "MCQ",
            "True/False",
            "Short Answer"
        ]
    )

    if st.button("Generate Quiz"):

        if topic:

            with st.spinner("Generating Quiz..."):

                quiz = Quiz_generator(
                    topic,
                    difficulty,
                    number,
                    question_type
                )

            st.markdown(quiz)

        else:
            st.warning("Please enter a topic.")

# -------------------- Notes Generator --------------------

elif feature == "Notes Generator":

    st.header("📖 Notes Generator")

    topic = st.text_input("Enter Topic")

    if st.button("Generate Notes"):

        if topic:

            with st.spinner("Generating Notes..."):

                notes = notesmaker(topic)

            st.markdown(notes)

        else:
            st.warning("Please enter a topic.")


elif feature == "Practice Paper Generator":

    st.header("📄 Practice Paper Generator")

    subject = st.text_input("Subject")

    topic = st.text_input("Topic")

    difficulty = st.selectbox(
        "Difficulty",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

    number = st.number_input(
        "Number of Questions",
        min_value=1,
        max_value=50,
        value=10
    )

    duration = st.selectbox(
        "Exam Duration",
        [
            "30 Minutes",
            "1 Hour",
            "1 Hour 30 Minutes",
            "2 Hours",
            "3 Hours"
        ]
    )

    total_marks = st.number_input(
        "Total Marks",
        min_value=10,
        max_value=200,
        value=50
    )

    if st.button("Generate Practice Paper"):

        if subject and topic:

            with st.spinner("Generating Practice Paper..."):

                paper = Practice_paper(
                    subject,
                    topic,
                    difficulty,
                    number,
                    duration,
                    total_marks
                )

            st.markdown(paper)

        else:
            st.warning("Please enter both Subject and Topic.")

elif feature == "Study Plan Generator":

    st.header("📅 Study Plan Generator")

    user_request = st.text_area(
        "Describe your goal or study requirements",
        placeholder="""
Example:

• I have my exams in 15 days.
• I can study 3 hours every day.
• I am weak in Algebra and Science.
• I want to score above 90%.
"""
    )

    if st.button("Generate Study Plan"):

        if user_request:

            with st.spinner("Creating your personalized study plan..."):

                analysis_report = analysis()

                plan = Study_plan(
                    user_request,
                    analysis_report
                )

            st.markdown(plan)

        else:
            st.warning("Please describe your study goals.")