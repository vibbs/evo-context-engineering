# The Evolution to Context Engineering & RAG

This repository contains practical code examples demonstrating the evolution from basic question-answering systems to sophisticated Retrieval-Augmented Generation (RAG) implementations. Each example builds upon the previous one, showcasing different techniques and best practices in context engineering.

## 🎯 Purpose

This repository supports a blog article titled ["The Evolution to Context Engineering & RAG"](https://www.blocksimplified.com/blog/the-evolution-to-context-engineering-and-rag) and provides hands-on examples of:

- Basic LLM usage without retrieval
- RAG implementation with vector databases
- Privacy and compliance considerations (PII handling)
- Source attribution and citations
- Advanced context engineering techniques
- Comprehensive evaluation methodologies

## 🏗️ Project Structure

```
evo-context-engineering/
├── 001-without-retrival/          # Basic Q&A without retrieval
├── 002-with-retrival-chromadb/    # RAG with ChromaDB
├── 003-with-pii-handling/         # Privacy-aware RAG
├── 004-with-citation/             # RAG with source attribution
├── 005-lost-in-the-middle/        # Context positioning strategies
├── 006-rag-evals/                 # Comprehensive evaluation system
├── .env.example                   # Environment variables template
├── .gitignore                     # Git ignore file
├── pyproject.toml                 # Project dependencies
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.13.2 or higher
- [uv](https://docs.astral.sh/uv/) package manager
- OpenAI API key

### Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd evo-context-engineering
```

2. **Set up environment:**
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. **Install dependencies:**
```bash
uv sync
```

4. **Activate the virtual environment:**
```bash
source .venv/bin/activate  # On macOS/Linux
# or
.venv\\Scripts\\activate   # On Windows
```

## 📚 Examples Overview

### [001 - Without Retrieval](./001-without-retrival/)

**What it shows:** Basic LLM usage without external knowledge sources.

**Key concepts:**
- Direct API interaction with OpenAI
- Limitations of parametric knowledge
- Baseline performance for comparison

**Run it:**
```bash
cd 001-without-retrival
uv run main.py
```

### [002 - With Retrieval (ChromaDB)](./002-with-retrival-chromadb/)

**What it shows:** Complete RAG pipeline using ChromaDB as vector database.

**Key concepts:**
- Vector embeddings and similarity search
- Document storage and retrieval
- Context-augmented generation

**Run it:**
```bash
cd 002-with-retrival-chromadb
uv run main.py
```

### [003 - With PII Handling](./003-with-pii-handling/)

**What it shows:** Privacy-aware RAG system with automatic PII detection and redaction.

**Key concepts:**
- PII detection patterns
- Data redaction techniques
- Privacy-first design principles
- Compliance considerations

**Run it:**
```bash
cd 003-with-pii-handling
uv run main.py
```

### [004 - With Citation](./004-with-citation/)

**What it shows:** RAG system providing proper source attribution and citations.

**Key concepts:**
- Source tracking and attribution
- Citation formatting
- Transparency and verification
- Academic-style referencing

**Run it:**
```bash
cd 004-with-citation
uv run main.py
```

### [005 - Lost in the Middle](./005-lost-in-the-middle/)

**What it shows:** Demonstrates and solves the "lost in the middle" problem in long contexts.

**Key concepts:**
- Attention patterns in LLMs
- Strategic context positioning
- Multiple mitigation strategies
- Performance comparison

**Run it:**
```bash
cd 005-lost-in-the-middle
uv run main.py
```

### [006 - RAG Evaluations](./006-rag-evals/)

**What it shows:** Comprehensive evaluation framework for RAG systems.

**Key concepts:**
- Retrieval metrics (precision, recall, F1)
- Answer quality assessment
- LLM-based evaluation
- Performance monitoring

**Run it:**
```bash
cd 006-rag-evals
uv run main.py
```

## 🔧 Dependencies

This project uses the following key dependencies:

- **openai** (≥1.35.0): OpenAI API client
- **chromadb** (≥0.5.0): Vector database for embeddings
- **python-dotenv** (≥1.0.0): Environment variable management
- **rich** (≥13.7.0): Terminal UI and formatting
- **pydantic** (≥2.7.0): Data validation and modeling
- **httpx** (≥0.27.0): HTTP client for API requests

## 🔒 Environment Variables

Create a `.env` file in the project root with:

```bash
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Python Environment
PYTHONDONTWRITEBYTECODE=1
```

## 🐳 Docker Support (Optional)

For production ChromaDB usage, you can run ChromaDB in Docker:

```bash
docker run -p 8000:8000 chromadb/chroma
```

Then update the ChromaDB client configuration in the examples to use the Docker instance.

## 📊 Learning Path

**Recommended order for exploring the examples:**

1. **Start with 001** - Understand the baseline without retrieval
2. **Move to 002** - See how retrieval improves responses
3. **Explore 003** - Learn about privacy and compliance
4. **Check 004** - Understand the importance of citations
5. **Study 005** - Learn advanced context engineering
6. **Finish with 006** - Learn how to evaluate your systems

## 🔍 Common Issues & Solutions

### ChromaDB Permission Issues
If you encounter permission issues with ChromaDB:
```bash
chmod -R 755 ./chroma_db/
```

### OpenAI API Errors
- Ensure your API key is valid and has sufficient credits
- Check rate limits if you encounter 429 errors
- Verify the model name is correct (`gpt-4o-mini`)

### Import Errors
If you see import errors:
```bash
uv sync --force-reinstall
```

## 🤝 Contributing

This repository is designed for educational purposes. If you find issues or have suggestions:

1. Open an issue describing the problem
2. Provide steps to reproduce
3. Suggest improvements or fixes

## 📄 License

This project is provided for educational purposes. Please check individual library licenses for production use.

## 🔗 Related Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [uv Package Manager](https://docs.astral.sh/uv/)
- [Rich Terminal UI](https://rich.readthedocs.io/)

## 📧 Questions?

Each example directory contains its own detailed README with specific instructions and concepts. Start there for detailed information about each technique.

Also, sample outputs and screenshots are provided in the respective example folders to illustrate expected behavior.

---

Built with ❤️ by [Vaibhav Doddihal](https://www.linkedin.com/in/vaibhavdod/) | [BlockSimplified](https://www.blocksimplified.com/)


**Happy coding! 🚀** Explore the evolution from basic LLM usage to sophisticated RAG systems with proper evaluation and best practices.

In future updates, we will start using frameworks like LangChain and LlamaIndex to further enhance these examples.