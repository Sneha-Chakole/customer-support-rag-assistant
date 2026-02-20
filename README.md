#  Customer Support RAG Assistant

A lightweight, fully local **Retrieval-Augmented Generation (RAG)**
based customer support chatbot that answers user queries related to
orders, returns, shipping, payments, warranty, and more.

The system uses semantic search over a curated FAQ knowledge base and
returns confidence-aware responses with safe fallback handling to
prevent hallucinations.

------------------------------------------------------------------------

##  Objective

Customer support teams repeatedly handle common queries such as return
policy, shipping time, payment issues, etc.\
This project demonstrates how a **production-style RAG assistant** can
automate such queries efficiently while maintaining reliability and
safety.

------------------------------------------------------------------------

##  High-Level Architecture

**Pipeline Flow**

User Query\
→ Text Embedding (MiniLM)\
→ Vector Search (ChromaDB)\
→ Hybrid Re-ranking\
→ Answer Extraction\
→ Confidence Scoring\
→ Streamlit UI

------------------------------------------------------------------------

##  Key Features

-   ✅ Retrieval-Augmented Generation (RAG)
-   ✅ Semantic search using SentenceTransformers
-   ✅ Hybrid keyword + semantic re-ranking
-   ✅ Confidence percentage scoring
-   ✅ Safe fallback for out-of-scope queries
-   ✅ Handles paraphrased and noisy inputs
-   ✅ User feedback capture (👍 / 👎)
-   ✅ Automated evaluation pipeline
-   ✅ Clean, professional Streamlit UI
-   ✅ Fully local (no external paid APIs)

------------------------------------------------------------------------

##  Project Structure

    Customer_Support_Rag/
    │
    ├── data/
    │   └── FAQ.txt
    ├── src/
    │   └── rag_pipeline.py
    ├── app.py
    ├── evaluate_rag.py
    ├── analyze_feedback.py
    ├── feedback_log.txt
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

##  Installation & Setup

### 1️ Clone the repository

``` bash
git clone <your-repo-url>
cd Customer_Support_Rag
```

### 2️ Create virtual environment (recommended)

``` bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️ Install dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

##  Running the Application

###  Step 1 --- Build Vector Database (first time only)

``` bash
python src/rag_pipeline.py
```

### 🔹 Step 2 --- Launch Streamlit UI

``` bash
streamlit run app.py
```



------------------------------------------------------------------------

##  Evaluation

Run automated evaluation:

``` bash
python evaluate_rag.py
```

Metrics reported:

-   Overall Accuracy\
-   Fallback Accuracy\
-   Retrieval relevance checks

------------------------------------------------------------------------

##  Confidence Scoring

Confidence is computed from a hybrid relevance score based on keyword
overlap and document richness, normalized to a percentage for
interpretability.

------------------------------------------------------------------------

##  Feedback Loop

Users can mark responses as helpful or not helpful. Feedback is stored
in **feedback_log.txt** to support future improvements.

------------------------------------------------------------------------

##  Guardrails & Safety

The assistant includes safeguards to prevent hallucinations:

-   minimum relevance threshold\
-   out-of-scope detection\
-   safe fallback response

------------------------------------------------------------------------

##  Limitations

-   Works only on provided FAQ knowledge base\
-   Lightweight heuristic re-ranking\
-   Confidence score is approximate\
-   Single-turn QA (no conversation memory)

------------------------------------------------------------------------

##  Future Enhancements

-   Cross-encoder semantic reranker\
-   Conversational memory\
-   Multi-language support\
-   Auto FAQ expansion from feedback\
-   Improved confidence calibration\
-   Cloud deployment

------------------------------------------------------------------------

##  Tech Stack

-   Python\
-   LangChain\
-   SentenceTransformers (MiniLM)\
-   ChromaDB\
-   Streamlit

------------------------------------------------------------------------

##  Author

**Sneha Chakole**

------------------------------------------------------------------------

##  Final Note

This project demonstrates a modular, evaluation-driven RAG pipeline
suitable for customer support automation and rapid prototyping of GenAI
assistants.
