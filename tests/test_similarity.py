import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data
with open("faq_data.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

# Extract all FAQ questions
faq_questions = [item["question"] for item in faq_data]

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embeddings for all FAQ questions
faq_embeddings = model.encode(faq_questions)

# Example user query (you can change this)
user_query = input("Enter your question: ")

print("User Query:")
print(user_query)

# Embed user query
user_embedding = model.encode([user_query])

# Compute cosine similarity
similarity_scores = cosine_similarity(user_embedding, faq_embeddings)[0]

# Find best match
best_match_index = np.argmax(similarity_scores)
best_score = similarity_scores[best_match_index]

best_faq = faq_data[best_match_index]

print("\nBest Matching FAQ:")
print("Question:", best_faq["question"])
print("Category:", best_faq["category"])
print("Similarity Score:", round(best_score, 3))

print("\nAnswer:")
print(best_faq["answer"])
