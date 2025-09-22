# 001 - Without Retrieval

## Overview

This example demonstrates a basic question-answering system using OpenAI's GPT model without any retrieval augmentation. The model relies solely on its training data to answer questions.

## What This Demonstrates

- **Basic LLM Usage**: Direct interaction with OpenAI's API
- **Limitations**: Shows what happens when the model doesn't have access to external knowledge
- **Baseline Performance**: Provides a comparison point for retrieval-augmented systems

## Key Concepts

- **Parametric Knowledge**: The model uses only knowledge encoded in its parameters during training
- **Knowledge Cutoff**: Limited to information available during training
- **Hallucination Risk**: Higher chance of generating incorrect information for recent or specialized topics

## Setup

1. Make sure you have set up your environment variables:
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

- The system will prompt you for questions
- Answers are generated based purely on the model's training data
- No external documents or knowledge bases are consulted
- Type 'quit' to exit the program

## Try These Questions

- "What is Python?" (Should work well - general knowledge)
- "What happened in the world yesterday?" (Will show limitations)
- "Tell me about the latest AI research from 2024" (May be outdated or inaccurate)

## Next Steps

Compare the results with the retrieval-augmented examples in the other folders to see how external knowledge improves accuracy and relevance.

---

## Sample Output

![alt text](image.png)