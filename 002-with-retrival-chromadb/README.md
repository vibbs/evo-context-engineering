# 002 - With Retrieval using ChromaDB

## Overview

This example demonstrates a Retrieval-Augmented Generation (RAG) system using ChromaDB for document storage and retrieval, combined with OpenAI's GPT model for generation.

## What This Demonstrates

- **Vector Database Usage**: ChromaDB for embedding storage and similarity search
- **RAG Pipeline**: Complete retrieve-then-generate workflow
- **Document Management**: Adding, storing, and querying documents
- **Context-Aware Generation**: Using retrieved documents to inform responses

## Key Concepts

- **Embeddings**: Vector representations of text for semantic similarity
- **Similarity Search**: Finding relevant documents based on query similarity
- **Context Injection**: Adding retrieved documents to the LLM prompt
- **Persistent Storage**: ChromaDB maintains document storage between sessions

## Architecture

```
User Query → ChromaDB Retrieval → Context + Query → OpenAI API → Response
```

## Setup

1. Set up environment variables:
   ```bash
   cp ../.env.example ../.env
   # Edit .env and add your OPENAI_API_KEY
   ```

2. Install dependencies (from project root):
   ```bash
   uv sync
   ```

3. (Optional) For production use, you can run ChromaDB with Docker:
   ```bash
   docker run -p 8000:8000 chromadb/chroma
   ```

## How to Run

```bash
# From this directory
uv run main.py
```

## Expected Behavior

1. The system will ask if you want to load sample documents
2. Documents are stored in a local ChromaDB instance (`./chroma_db/`)
3. When you ask questions, the system:
   - Searches for relevant documents
   - Uses them as context for generating answers
   - Provides more accurate, grounded responses

## Try These Questions

- "What is Python?" (Should find and use the Python document)
- "Tell me about RAG" (Should retrieve the RAG explanation)
- "How do vector databases work?" (Should find the ChromaDB document)
- "What is machine learning?" (Should use the ML document)

## Features

- **Document Storage**: Persistent ChromaDB storage
- **Semantic Search**: Embedding-based document retrieval
- **Contextual Answers**: Responses grounded in retrieved documents
- **Sample Data**: Pre-loaded documents for testing

## Configuration

- **Collection Name**: `documents` (configurable)
- **Retrieval Count**: Top 3 documents (configurable)
- **Model**: `gpt-4o-mini` (configurable)

## Next Steps

- Compare responses with the non-retrieval example
- Try adding your own documents
- Experiment with different retrieval parameters


---

## Sample Output

### With out the context addition 
and soft system prompt:

![alt text](image.png)

### With context addition
and soft system prompt:

![alt text](image-1.png)


### With out the context addition
and strict system prompt:

![alt text](image-2.png)