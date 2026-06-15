import streamlit as st

from db import create_db
from db import insert_result

from resume_parser import read_resume

from question_generator import generate_questions

from evaluator import evaluate_answer

from pdf_report import generate_pdf


# ==========================================
# INITIALIZATION
# ==========================================

create_db()

st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎯",
    layout="wide"
)

# ==========================================
# HEADER
# ==========================================

st.title("🎯 AI Interview Panel Simulator")

st.markdown("""
Upload your resume and attend an AI-powered interview.
Questions will be generated automatically based on your resume.
""")

st.divider()

# ==========================================
# CANDIDATE DETAILS
# ==========================================

col1, col2 = st.columns(2)

with col1:

    candidate_name = st.text_input(
        "Enter Candidate Name"
    )

with col2:

    role = st.selectbox(
        "Select Role",
        [
            "Python Developer",
            "Java Developer",
            "Data Analyst",
            "AI Engineer",
            "Full Stack Developer"
        ]
    )

# ==========================================
# RESUME UPLOAD
# ==========================================

uploaded_resume = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# ==========================================
# GENERATE QUESTIONS
# ==========================================

if st.button("Generate Interview Questions"):

    if candidate_name == "":
        st.error("Please enter candidate name")

    elif uploaded_resume is None:
        st.error("Please upload resume")

    else:

        with st.spinner("Reading Resume..."):

            resume_text = read_resume(
                uploaded_resume
            )

        with st.spinner("Generating Questions..."):

            questions = generate_questions(
                resume_text
            )

        st.session_state.questions = questions

        st.success("Questions Generated Successfully")

# ==========================================
# DISPLAY QUESTIONS
# ==========================================

if "questions" in st.session_state:

    st.divider()

    st.header("Interview Round")

    answers = []

    for index, question in enumerate(
            st.session_state.questions):

        st.subheader(
            f"Question {index+1}"
        )

        st.write(question)

        answer = st.text_area(
            label=f"Answer for Question {index+1}",
            key=f"answer_{index}",
            height=120
        )

        answers.append(answer)

    # ======================================
    # SUBMIT INTERVIEW
    # ======================================

    if st.button("Submit Interview"):

        report_data = []

        total_score = 0

        st.divider()

        st.header("Evaluation Report")

        for question, answer in zip(
                st.session_state.questions,
                answers):

            if answer.strip() == "":
                answer = "No Answer Provided"

            result = evaluate_answer(
                question,
                answer
            )

            score = result.get(
                "score",
                0
            )

            feedback = result.get(
                "feedback",
                "No feedback"
            )

            total_score += score

            insert_result(
                question,
                answer,
                score,
                feedback
            )

            st.subheader("Question")

            st.write(question)

            st.subheader("Your Answer")

            st.write(answer)

            st.metric(
                label="Score",
                value=f"{score}/10"
            )

            st.info(feedback)

            st.divider()

            report_data.append(
                f"""
                Question: {question}
                <br/><br/>

                Answer: {answer}
                <br/><br/>

                Score: {score}
                <br/><br/>

                Feedback: {feedback}
                """
            )

        # ==================================
        # FINAL SCORE
        # ==================================

        final_score = round(
            total_score /
            len(st.session_state.questions),
            2
        )

        st.success(
            f"Overall Interview Score : {final_score}/10"
        )

        # ==================================
        # FINAL RESULT
        # ==================================

        if final_score >= 8:

            recommendation = \
                "Highly Recommended"

        elif final_score >= 6:

            recommendation = \
                "Recommended"

        else:

            recommendation = \
                "Needs Improvement"

        st.subheader(
            "Hiring Recommendation"
        )

        st.write(
            recommendation
        )

        # ==================================
        # GENERATE PDF
        # ==================================

        pdf_file = generate_pdf(
            report_data
        )

        st.divider()

        st.subheader(
            "Download Interview Report"
        )

        with open(
                pdf_file,
                "rb") as file:

            st.download_button(
                label="Download PDF Report",
                data=file,
                file_name="Interview_Report.pdf",
                mime="application/pdf"
            )

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <center>
    <h5 style='color:green'>
    © <b>www.anudip.org</b> All Rights Reserved
    </h5>
    </center>
    """,
    unsafe_allow_html=True
)
