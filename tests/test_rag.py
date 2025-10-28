from src.chains.rag_chain import RAGChain
from src.loaders.pdf_loader import PDFLoader
from src.loaders.text_loader import TextLoader
from src.embeddings.openai_embeddings import OpenAIEmbeddings
from src.retriever.faiss_retriever import FAISSRetriever
import unittest

class TestRAG(unittest.TestCase):

    def setUp(self):
        self.pdf_loader = PDFLoader()
        self.text_loader = TextLoader()
        self.embeddings = OpenAIEmbeddings()
        self.retriever = FAISSRetriever()
        self.rag_chain = RAGChain(self.retriever, self.embeddings)

    def test_pdf_loading(self):
        documents = self.pdf_loader.load("data/docs/sample.pdf")
        self.assertIsNotNone(documents)
        self.assertGreater(len(documents), 0)

    def test_text_loading(self):
        documents = self.text_loader.load("data/docs/sample.txt")
        self.assertIsNotNone(documents)
        self.assertGreater(len(documents), 0)

    def test_embedding_generation(self):
        sample_text = "This is a test."
        embeddings = self.embeddings.embed(sample_text)
        self.assertIsNotNone(embeddings)
        self.assertEqual(len(embeddings), self.embeddings.embedding_dim)

    def test_retrieval(self):
        sample_text = "This is a test."
        self.embeddings.embed(sample_text)
        results = self.retriever.retrieve(sample_text)
        self.assertIsNotNone(results)
        self.assertGreater(len(results), 0)

    def test_rag_chain_response(self):
        query = "What is the test about?"
        response = self.rag_chain.generate_response(query)
        self.assertIsNotNone(response)
        self.assertIsInstance(response, str)

if __name__ == '__main__':
    unittest.main()