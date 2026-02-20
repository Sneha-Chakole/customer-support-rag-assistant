import os
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

# ==============================
# 🔥 Paths
# ==============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

# ==============================
# 🔎 Load retriever (singleton style)
# ==============================
def load_retriever():
    embeddings = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    return vectorstore.as_retriever(search_kwargs={"k": 4})


# Load once
retriever = load_retriever()

# ==============================
# 🚀 MAIN ANSWER FUNCTION
# ==============================
def get_answer(query: str):
    docs = retriever.invoke(query)

    best_doc = None
    best_score = 0
    MIN_SCORE = 2.5

    if docs:
        for doc in docs:
            text_lower = doc.page_content.lower()

            # keyword overlap (ignore small words)
            keyword_score = sum(
                word in text_lower
                for word in query.lower().split()
                if len(word) > 3
            )

            # small length bonus
            length_bonus = min(len(text_lower) / 200, 1)

            score = keyword_score + length_bonus

            if score > best_score:
                best_score = score
                best_doc = doc

    # ✅ Answer found
    if best_doc and best_score >= MIN_SCORE:
        text = best_doc.page_content.strip()

        if "A:" in text:
            answer = text.split("A:", 1)[1].split("\n")[0].strip()
        else:
            answer = text

        return {
            "answer": answer,
            "score": best_score,
            "found": True
        }

    # ❌ Fallback
    return {
        "answer": "Sorry, I couldn't find relevant information.",
        "score": 0,
        "found": False
    }