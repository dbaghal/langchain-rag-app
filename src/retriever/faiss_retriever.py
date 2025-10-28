class FAISSRetriever:
    def __init__(self, index):
        self.index = index

    def retrieve(self, query_vector, top_k=5):
        distances, indices = self.index.search(query_vector, top_k)
        return indices, distances

    def add_documents(self, documents, embeddings):
        self.index.add(embeddings)