# 006 - RAG Evaluations

## Overview

This example demonstrates comprehensive evaluation metrics and techniques for assessing the performance of RAG (Retrieval-Augmented Generation) systems.

## What This Demonstrates

- **Retrieval Metrics**: Precision, Recall, and F1 scores for document retrieval
- **Generation Quality**: Relevance, faithfulness, and completeness of answers
- **Performance Tracking**: Response time and system efficiency
- **Automated Evaluation**: LLM-based quality assessment
- **Comprehensive Reporting**: Detailed evaluation results and analytics

## Evaluation Metrics

### Retrieval Metrics
- **Precision**: Accuracy of retrieved documents (relevant docs / total retrieved)
- **Recall**: Coverage of relevant documents (relevant retrieved / total relevant)
- **F1 Score**: Harmonic mean of precision and recall

### Answer Quality Metrics
- **Relevance**: How well the answer addresses the question (1-5 scale)
- **Faithfulness**: How well the answer is grounded in retrieved context (1-5 scale)
- **Completeness**: How comprehensive the answer is vs. expected answer (1-5 scale)

### Performance Metrics
- **Response Time**: Time taken to generate each response
- **Throughput**: Questions processed per second

## Evaluation Process

1. **Test Case Setup**: Define questions, expected answers, and relevant documents
2. **System Execution**: Run RAG pipeline on test cases
3. **Retrieval Analysis**: Compare retrieved vs. expected documents
4. **Answer Assessment**: LLM-based evaluation of answer quality
5. **Results Aggregation**: Calculate averages and generate reports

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

1. Sample documents and test cases are loaded
2. Each test case is evaluated:
   - Documents are retrieved for the question
   - An answer is generated using retrieved context
   - Retrieval metrics are calculated
   - Answer quality is assessed using LLM evaluation
3. Results are displayed in a comprehensive table
4. Optionally save detailed results to JSON

## Sample Output

```
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Metric             ┃ Score ┃ Description               ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ Retrieval Precision│ 0.850 │ Accuracy of retrieved docs│
│ Retrieval Recall   │ 0.750 │ Coverage of relevant docs │
│ Retrieval F1       │ 0.797 │ Harmonic mean of P&R      │
│ Answer Relevance   │ 0.900 │ How relevant the answer is│
│ Answer Faithfulness│ 0.875 │ Grounded in context       │
│ Answer Completeness│ 0.825 │ How complete the answer is│
│ Avg Response Time  │ 2.340s│ Average response time     │
┗━━━━━━━━━━━━━━━━━━━━┷━━━━━━━┷━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## Test Cases Structure

Each test case includes:
- **Question**: The query to evaluate
- **Expected Answer**: What a good answer should contain
- **Relevant Document IDs**: Which documents should be retrieved
- **Metadata**: Additional context for analysis

## LLM-Based Evaluation

The system uses GPT-4 to evaluate:
- **Relevance**: "Rate how relevant this answer is to the question (1-5)"
- **Faithfulness**: "Rate how well this answer is supported by the context (1-5)"  
- **Completeness**: "Rate how complete this answer is vs. the expected answer (1-5)"

## Real-World Applications

- **System Benchmarking**: Compare different RAG configurations
- **A/B Testing**: Evaluate system improvements
- **Quality Monitoring**: Continuous performance tracking
- **Research**: Academic evaluation of RAG techniques
- **Production Monitoring**: Live system performance assessment

## Advanced Features

- **Batch Evaluation**: Process multiple test cases efficiently
- **Statistical Analysis**: Confidence intervals and significance testing
- **Error Analysis**: Identify common failure patterns
- **Performance Profiling**: Bottleneck identification
- **Custom Metrics**: Extensible evaluation framework

## Best Practices

1. **Diverse Test Cases**: Cover various question types and domains
2. **Gold Standard**: Use human-annotated expected answers
3. **Multiple Evaluators**: Combine automatic and human evaluation
4. **Continuous Monitoring**: Regular evaluation of production systems
5. **Iterative Improvement**: Use results to guide system enhancements

## Export Options

- **JSON Format**: Detailed results for further analysis
- **CSV Export**: Import into spreadsheet tools
- **Dashboard Integration**: Connect to monitoring systems
- **Report Generation**: Automated evaluation reports

## Next Steps

- Create your own test cases for your domain
- Implement custom evaluation metrics
- Set up continuous evaluation pipelines
- Compare different RAG system configurations


---

## Sample Output

![alt text](image.png)