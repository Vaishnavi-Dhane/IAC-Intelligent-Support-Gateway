import json
import numpy as np

from config import THRESHOLD, TOP_K
from engine.embedder import Embedder
from engine.retriever import Retriever
from engine.generator import generate_answer


class RAGPipeline:

    def __init__(self):

        # Load FAQ data
        with open("data/faq_data.json", "r", encoding="utf-8") as f:
            faq_data = json.load(f)

        self.questions = [item["question"] for item in faq_data]
        self.answers = [item["answer"] for item in faq_data]

        # Combine question + answer for embedding
        self.documents = [
             item["question"] + " " + item["answer"]
             for item in faq_data
             ]

        # Initialize embedder
        self.embedder = Embedder()

        print("🔄 Generating FAQ embeddings...")
        self.embeddings = self.embedder.encode(self.documents)

        # Initialize retriever
        self.retriever = Retriever(self.questions, self.embeddings)

    def ask(self, user_query):

        # Convert user query to embedding
        query_embedding = self.embedder.encode([user_query])

        # Retrieve similarity
        best_index, best_score, scores = self.retriever.search(query_embedding)

        print(f"\nSimilarity Score: {best_score:.4f}")

        # HIGH CONFIDENCE
        if best_score >= THRESHOLD:

            return self.answers[best_index]

        # LOW CONFIDENCE → RAG
        else:

            print("⚠️ Low confidence → Using RAG")

            top_indices = np.argsort(scores)[-TOP_K:][::-1]

            context = ""

            for idx in top_indices:
                context += self.answers[idx] + "\n"

            prompt = f"""
You are an official assistant for Industry Academia Community (IAC).

Answer ONLY using the context below.

Context:
{context}

Question:
{user_query}

Answer:
"""

            return generate_answer(prompt)