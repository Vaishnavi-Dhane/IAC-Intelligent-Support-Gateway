import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from groq import Groq

# -----------------------------
# CONFIG
# -----------------------------
HIGH_THRESHOLD = 0.75
MEDIUM_THRESHOLD = 0.60
TOP_K = 5
EMBED_MODEL = "all-MiniLM-L6-v2"

# GROQ API KEY
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# -----------------------------
# LOAD FAQ DATA
# -----------------------------
with open("data/faq_data.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

questions = [
    item["question"] + " " + item["answer"]
    for item in faq_data
]
answers = [item["answer"] for item in faq_data]

# -----------------------------
# LOAD EMBEDDING MODEL
# -----------------------------
print("🔄 Loading embedding model...")
embedder = SentenceTransformer(EMBED_MODEL)

# -----------------------------
# EMBED FAQ QUESTIONS
# -----------------------------
print("🔄 Generating FAQ embeddings...")
faq_embeddings = embedder.encode(questions)

# -----------------------------
# USER QUERY
# -----------------------------
user_query = input("\nAsk your question: ")
query_embedding = embedder.encode([user_query])

# -----------------------------
# SIMILARITY SEARCH
# -----------------------------
scores = cosine_similarity(query_embedding, faq_embeddings)[0]
best_index = np.argmax(scores)
best_score = scores[best_index]

print(f"\nSimilarity Score: {best_score:.4f}")

# -----------------------------
# CONFIDENCE CHECK
# -----------------------------
if best_score >= HIGH_THRESHOLD:
    print("\n🟢 High Confidence Match:")
    print(answers[best_index])

elif best_score >= MEDIUM_THRESHOLD:
    print("\n🟡 Medium Confidence Match:")
    print("Returning most relevant FAQ answer:\n")
    print(answers[best_index])

else:
    print("\n🔴 Low confidence detected")
    print("🔁 Triggering REAL RAG...\n")

    # -----------------------------
    # RETRIEVE TOP-K CONTEXT
    # -----------------------------
    top_indices = np.argsort(scores)[-TOP_K:][::-1]

    context = ""
    for idx in top_indices:
        context += f"- {answers[idx]}\n"

    print("📚 Retrieved Context:")
    print(context)

    # -----------------------------
    # CALL GROQ LLM
    # -----------------------------
    client = Groq(api_key=GROQ_API_KEY)

    completion = client.chat.completions.create(
    model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are an official assistant for Industry Academia Community (IAC). Answer strictly using provided context."
            },
            {
                "role": "user",
                "content": f"""
Answer ONLY using the provided context.
If the answer is not present in the context, reply exactly:
"The requested information is not available in the official FAQs."

Context:
{context}

Question:
{user_query}
"""
            }
        ],
        temperature=0.1,
        max_tokens=200
    )

    print("\n🤖 Generated Answer:")
    print(completion.choices[0].message.content)