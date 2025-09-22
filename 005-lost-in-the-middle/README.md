# 005 - Lost in the Middle

## Overview

This example demonstrates the "Lost in the Middle" problem in RAG systems, where information placed in the middle of long contexts gets ignored by LLMs, and showcases strategies to mitigate this issue.

## What This Demonstrates

- **Lost in the Middle Problem**: How LLMs pay less attention to middle content
- **Context Positioning**: Strategic placement of important information
- **Mitigation Strategies**: Multiple approaches to solve the problem
- **Performance Comparison**: Side-by-side comparison of different methods

## The Problem

Research shows that Large Language Models exhibit a "U-shaped" attention pattern:
- **High attention** to content at the **beginning** of the context
- **High attention** to content at the **end** of the context  
- **Low attention** to content in the **middle** of long contexts

This means critical information placed in the middle might be ignored!

## Mitigation Strategies

### 1. Naive Concatenation (Baseline)
- Simply concatenates all retrieved documents
- Demonstrates the problem when important info is in the middle

### 2. Strategic Positioning  
- Places most relevant documents at beginning and end
- Keeps less relevant documents in the middle
- Leverages the natural attention pattern

### 3. Summary-First Approach
- Provides a summary of all documents first
- Then includes full document content
- Gives the model an overview before diving into details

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

1. Documents are loaded and shuffled to randomize positions
2. One document contains **critical information** about Python's GIL
3. The system runs three different context strategies:
   - **Naive**: Simple concatenation
   - **Optimized**: Strategic positioning  
   - **Summary-first**: Overview then details
4. Compare how well each method finds the critical information

## Try This Question

**"What are Python's threading limitations?"**

The answer should mention the Global Interpreter Lock (GIL), but depending on where that document appears in the context, different strategies will perform differently.

## Test Scenarios

- **Document 3** contains the critical GIL information
- When it's positioned in the middle, naive concatenation might miss it
- Strategic positioning should place it at beginning or end
- Summary-first should highlight it in the overview

## Expected Results

| Strategy      | Performance | Reason                            |
| ------------- | ----------- | --------------------------------- |
| Naive         | Variable    | Depends on random document order  |
| Strategic     | Better      | Important docs at attention peaks |
| Summary-first | Best        | Overview ensures visibility       |

## Real-World Impact

This problem affects:
- **Long Documents**: Research papers, legal documents, technical manuals
- **Multi-source RAG**: When combining many sources
- **Context Windows**: As context lengths increase, middle content suffers

## Solutions in Practice

1. **Relevance Ranking**: Always put most relevant content first/last
2. **Chunking Strategy**: Break long documents into focused chunks
3. **Hierarchical Summaries**: Provide overviews before details
4. **Attention Guidance**: Use prompting to direct model attention

## Research Background

Based on research papers like:
- "Lost in the Middle: How Language Models Use Long Contexts"
- Studies on attention patterns in transformer models
- RAG performance analysis across context lengths

## Next Steps

- Test with your own long documents
- Experiment with different positioning strategies
- Measure performance differences quantitatively


---

## Sample Output


![alt text](image.png)

> As you can see the output was actually proper, as I can't display with huge document context here. Would encourage to actually dump a big python book or research paper as document to see the effect.