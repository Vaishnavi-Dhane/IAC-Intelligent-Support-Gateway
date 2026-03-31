import json
from sentence_transformers import SentenceTransformer

# Load FAQ data
with open("faq_data.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

# Take one sample question
sample_question = faq_data[0]["question"]

print("Sample Question:")
print(sample_question)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embedding
embedding = model.encode(sample_question)

print("\nEmbedding details:")
print("Type:", type(embedding))
print("Length (dimensions):", len(embedding))
print("First 10 values:", embedding[:10])
