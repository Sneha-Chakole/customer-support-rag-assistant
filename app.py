import os
import streamlit as st
from src.rag_pipeline import get_answer

# ==============================
# 🔥 Page Config
# ==============================
st.set_page_config(
    page_title="Customer Support Assistant",
    page_icon="🛍️",
    layout="centered"
)

# ==============================
# 🎨 Professional CSS
# ==============================
st.markdown("""
<style>

/* App background */
.stApp {
    background-color: #121417;
}

/* Title */
.main-title {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    color: #E6EAF0;
}

/* Subtitle */
.sub-text {
    text-align: center;
    color: #AAB2BF;
    margin-bottom: 30px;
    font-size: 15px;
}

/* Input */
.stTextInput>div>div>input {
    background-color: #1B1F24;
    color: #E6EAF0;
    border-radius: 8px;
    border: 1px solid #2A2F36;
}

/* Button */
.stButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
}

/* Answer box */
.answer-box {
    background-color: #1B1F24;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #2A2F36;
    font-size: 16px;
    color: #E6EAF0;
}

/* Footer */
.footer {
    text-align:center;
    margin-top:40px;
    color:#8B93A1;
    font-size:13px;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# 🔥 Paths
# ==============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FEEDBACK_PATH = os.path.join(BASE_DIR, "feedback_log.txt")

# ==============================
# 🔢 Confidence % converter
# ==============================
def score_to_percentage(score: float) -> int:
    pct = min(max(int((score / 5) * 100), 5), 99)
    return pct

# ==============================
# 🧠 Header
# ==============================
st.markdown(
    '<div class="main-title">🛍️ Customer Support Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-text">Ask about orders, returns, shipping, warranty and more</div>',
    unsafe_allow_html=True
)

query = st.text_input(
    "💬 Enter your question",
    placeholder="e.g., What is your return policy?"
)

# ==============================
# 🚀 Get Answer
# ==============================
if st.button("🔍 Get Answer", use_container_width=True):

    if not query.strip():
        st.warning("Please enter a valid question.")
    else:
        result = get_answer(query)

        if result["found"]:
            answer = result["answer"]
            score = result["score"]

            # 🔢 convert to %
            confidence_pct = score_to_percentage(score)

            st.markdown(
                f"""
                <div class="answer-box">
                {answer}
                <br><br>
                <span style="color:#F59E0B;font-weight:600;">
                Confidence: {confidence_pct}%
                </span>
                </div>
                """,
                unsafe_allow_html=True
            )

            # 👍 👎 Feedback
            col1, col2 = st.columns(2)

            with col1:
                if st.button("👍 Helpful"):
                    with open(FEEDBACK_PATH, "a", encoding="utf-8") as f:
                        f.write(f"Query: {query}\n")
                        f.write(f"Answer: {answer}\n")
                        f.write("Feedback: y\n")
                        f.write("-" * 50 + "\n")
                    st.toast("Thanks for the feedback!")

            with col2:
                if st.button("👎 Not Helpful"):
                    with open(FEEDBACK_PATH, "a", encoding="utf-8") as f:
                        f.write(f"Query: {query}\n")
                        f.write(f"Answer: {answer}\n")
                        f.write("Feedback: n\n")
                        f.write("-" * 50 + "\n")
                    st.toast("Feedback noted!")

        else:
            st.error(result["answer"])

# ==============================
# 📌 Footer
# ==============================
st.markdown(
    '<div class="footer">Built with RAG • SentenceTransformers • Chroma</div>',
    unsafe_allow_html=True
)