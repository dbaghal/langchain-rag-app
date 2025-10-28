# langchain-rag-app

## Overview
This project implements a Retrieval-Augmented Generation (RAG) application using LangChain. The application combines retrieval techniques with generative models to enhance the quality of responses generated from user queries.

## Project Structure
```
langchain-rag-app
├── src
│   ├── app.py                # Main entry point of the application
│   ├── config.py             # Configuration settings
│   ├── chains
│   │   └── rag_chain.py      # RAG chain logic
│   ├── loaders
│   │   ├── pdf_loader.py     # PDF document loader
│   │   └── text_loader.py    # Text file loader
│   ├── embeddings
│   │   └── openai_embeddings.py # OpenAI embeddings interface
│   ├── retriever
│   │   └── faiss_retriever.py # FAISS-based retriever
│   ├── prompts
│   │   └── qa_prompt.txt     # Prompt template for Q&A
│   └── utils
│       └── tokenizer.py      # Tokenization utilities
├── data
│   └── docs                  # Directory for document files
├── notebooks
│   └── demo.ipynb           # Jupyter notebook for demonstration
├── tests
│   └── test_rag.py          # Unit tests for the application
├── .env.example              # Environment variable template
├── requirements.txt          # Python dependencies
├── pyproject.toml           # Project configuration
└── README.md                 # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd langchain-rag-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables by copying `.env.example` to `.env` and filling in the necessary values.

## Usage
To run the application, execute the following command:
```
python src/app.py
```

## Testing
To run the unit tests, use:
```
pytest tests/test_rag.py
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details."# langchain-rag-app" 
