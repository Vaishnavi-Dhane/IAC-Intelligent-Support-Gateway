import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# STEP 4 CONFIGURATION
# -----------------------------
THRESHOLD = 0.75
MODEL_NAME = "all-MiniLM-L6-v2"

# -----------------------------
# LOAD FAQ DATA
# -----------------------------
with open("faq_data.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

faq_questions = [item["question"] for item in faq_data]

# -----------------------------
# LOAD MODEL & EMBEDDINGS
# -----------------------------
model = SentenceTransformer(MODEL_NAME)
faq_embeddings = model.encode(faq_questions)

# -----------------------------
# USER QUERY
# -----------------------------
user_query = input("Ask your question: ")

query_embedding = model.encode([user_query])

# -----------------------------
# SIMILARITY SEARCH
# -----------------------------
similarity_scores = cosine_similarity(query_embedding, faq_embeddings)[0]

best_index = np.argmax(similarity_scores)
best_score = similarity_scores[best_index]
best_faq = faq_data[best_index]

# -----------------------------
# STEP 4: CONFIDENCE DECISION
# -----------------------------
print("\n🔍 Best Match Analysis")
print("Matched Question:", best_faq["question"])
print("Category:", best_faq["category"])
print(f"Similarity Score: {best_score:.3f}")

print("\n🧠 Final Decision:")

if best_score >= THRESHOLD:
    print("✅ High confidence match")
    print("\nAnswer:")
    print(best_faq["answer"])
else:
    print("❌ Low confidence match")
    print("\nSorry, I couldn't find a reliable answer to your question.")
    print("Please check the official IAC resources or try rephrasing.")
