class RAGChain:
    def __init__(self, retriever, generator):
        self.retriever = retriever
        self.generator = generator

    def process_query(self, query):
        retrieved_docs = self.retriever.retrieve(query)
        response = self.generate_response(query, retrieved_docs)
        return response

    def generate_response(self, query, retrieved_docs):
        context = self.format_context(retrieved_docs)
        prompt = self.create_prompt(query, context)
        response = self.generator.generate(prompt)
        return response

    def format_context(self, retrieved_docs):
        return "\n".join(doc.content for doc in retrieved_docs)

    def create_prompt(self, query, context):
        return f"Given the following context:\n{context}\n\nAnswer the question: {query}"