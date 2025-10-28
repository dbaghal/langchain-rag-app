from langchain.chains import RAGChain
from langchain.loaders import PDFLoader, TextLoader
from langchain.embeddings import OpenAIEmbeddings
from langchain.retriever import FAISSRetriever
from langchain.utils import Tokenizer
import os

def main():
    # Load configuration
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise ValueError("API_KEY environment variable not set.")

    # Initialize loaders
    pdf_loader = PDFLoader("data/docs/sample.pdf")
    text_loader = TextLoader("data/docs/sample.txt")

    # Load documents
    documents = pdf_loader.load() + text_loader.load()

    # Initialize embeddings
    embeddings = OpenAIEmbeddings(api_key=api_key)

    # Initialize retriever
    retriever = FAISSRetriever(embeddings=embeddings)

    # Initialize RAG chain
    rag_chain = RAGChain(retriever=retriever)

    # Example query
    query = "What is the main topic of the documents?"
    response = rag_chain.process_query(query)

    print("Response:", response)

if __name__ == "__main__":
    main()