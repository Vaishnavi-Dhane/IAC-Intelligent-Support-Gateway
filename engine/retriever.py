import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class Retriever:

    def __init__(self, questions, embeddings):
        self.questions = questions
        self.embeddings = embeddings

    def search(self, query_embedding):

        scores = cosine_similarity(query_embedding, self.embeddings)[0]

        best_index = np.argmax(scores)
        best_score = scores[best_index]

        return best_index, best_score, scores