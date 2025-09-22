# 004 - With Citation

## Overview

This example demonstrates a RAG system that provides citations and source attribution for generated answers, enabling transparency and verification of information.

## What This Demonstrates

- **Source Attribution**: Every answer includes citations to source documents
- **Transparency**: Users can verify where information comes from
- **Academic-Style Citations**: Proper referencing format
- **Trust Building**: Credible responses with verifiable sources

## Key Concepts

- **Citation Metadata**: Documents include author, source, URL, and date information
- **Reference Tracking**: System tracks which documents are used for each answer
- **Source Formatting**: Professional citation display
- **Verification**: Users can check original sources

## Citation Format

Each document includes:
- **Title**: Document title
- **Author**: Document author (optional)
- **Source**: Publication or website name
- **URL**: Link to original document (optional)
- **Date**: Publication date
- **Excerpt**: Relevant portion used in the answer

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

## How to Run

```bash
# From this directory
uv run main.py
```

## Expected Behavior

1. Sample documents with full citation metadata are loaded
2. When answering questions, the system:
   - Retrieves relevant documents
   - Generates answers with inline citations (e.g., [Source 1])
   - Displays complete citation information below the answer
3. Citations include title, author, source, URL, and relevant excerpts

## Try These Questions

- "What is Python?" (Should cite Python documentation)
- "Explain RAG systems" (Should reference AI research)
- "How do vector databases work?" (Should cite database literature)
- "What are Large Language Models?" (Should reference AI research)

## Citation Features

- **Inline References**: [Source 1], [Source 2] format in answers
- **Complete Citations**: Full bibliographic information
- **Relevant Excerpts**: Shows which part of the document was used
- **Multiple Sources**: Can cite multiple documents per answer
- **Professional Format**: Academic-style citation display

## Sample Citation Output

```
Answer: Python is a high-level programming language [Source 1] that is widely used 
for AI applications [Source 2].

Citations:
[Source 1] Python Programming Language Overview by Python Software Foundation 
    (Python.org Documentation)
    URL: https://www.python.org/doc/essays/blurb/
    Excerpt: Python is a high-level, interpreted programming language...

[Source 2] AI Applications with Python by Dr. Jane Smith (AI Research Quarterly)
    URL: https://example.com/ai-python
    Excerpt: Python has become the de facto language for AI development...
```

## Real-World Applications

- **Research Assistance**: Academic research with proper citations
- **Legal Research**: Legal documents with case law references
- **Medical Information**: Health information with medical literature citations
- **News Analysis**: Current events with news source attribution
- **Technical Documentation**: Software docs with official source references

## Benefits

- **Credibility**: Answers are more trustworthy with sources
- **Verification**: Users can check original sources
- **Transparency**: Clear about information origins
- **Academic Integrity**: Proper attribution prevents plagiarism
- **Compliance**: Meets citation requirements for formal use

## Next Steps

- Add your own documents with citation metadata
- Experiment with different citation formats
- Compare user trust with and without citations


---

## Sample Output


![alt text](image.png)