import streamlit as st
from data import QUESTIONS, RESULTS
from engine import QuizEngine

st.set_page_config(
    page_title="Какая ты структура стали? | Тест Трикки",
    page_icon="⚙️",
    layout="centered",
)

st.markdown("""
    <style>
    .result-card {
        padding: 24px;
        border-radius: 15px;
        background-color: #1e2129;
        border: 2px solid #ff4b4b;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚙️ Какая ты фаза стали на диаграмме Fe–C?")
st.caption("Специальный тест для выживающих в Бауманке. Отвечай честно, от этого зависит твоя термообработка.")

engine = QuizEngine(RESULTS)

with st.form("quiz_form"):
    selected_options = []
    for i, question in enumerate(QUESTIONS):
        st.subheader(question.text)
        
        choice = st.radio(
            label="Выбери вариант:",
            options=question.options,
            key=f"q_{i}",
            index=None,
            label_visibility="collapsed",
        )
        selected_options.append(choice)
        st.divider()

    submitted = st.form_submit_button("🔬 Узнать свою микроструктуру!", use_container_width=True)

if submitted:
    if any(opt is None for opt in selected_options):
        st.warning("Эй, инженер! Ответь на все 10 вопросов, иначе диаграмма не построится.")
    else:
        winner_result, scores = engine.evaluate(selected_options)

        st.balloons()
        st.markdown(f"""
        <div class="result-card">
            <h2>{winner_result.title}</h2>
            <p style="font-size: 18px; line-height: 1.6;">{winner_result.text}</p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader("📊 Твой фазовый состав:")
        total_questions = len(QUESTIONS)
        for phase, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
            percent = int((score / total_questions) * 100)
            st.write(f"**{phase}:** {percent}%")
            st.progress(score / total_questions)
