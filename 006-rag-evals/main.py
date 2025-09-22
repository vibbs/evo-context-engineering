"""
006 - RAG Evaluations
This example demonstrates various evaluation metrics and techniques for assessing
the performance of RAG (Retrieval-Augmented Generation) systems.
"""

import os
import json
import time
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from pydantic import BaseModel

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize rich console
console = Console()


@dataclass
class EvaluationMetrics:
    """Container for evaluation metrics."""

    retrieval_precision: float = 0.0
    retrieval_recall: float = 0.0
    retrieval_f1: float = 0.0
    answer_relevance: float = 0.0
    answer_faithfulness: float = 0.0
    answer_completeness: float = 0.0
    response_time: float = 0.0


class TestCase(BaseModel):
    """Test case for RAG evaluation."""

    id: str
    question: str
    expected_answer: str
    relevant_doc_ids: List[str]
    metadata: Dict[str, Any] = {}


class Document(BaseModel):
    """Document model for evaluation."""

    id: str
    content: str
    title: str
    metadata: Dict[str, Any] = {}


class RAGEvaluator:
    """Comprehensive RAG evaluation system."""

    def __init__(self):
        self.documents: List[Document] = []
        self.test_cases: List[TestCase] = []

    def add_documents(self, documents: List[Document]) -> None:
        """Add documents to the knowledge base."""
        self.documents.extend(documents)

    def add_test_cases(self, test_cases: List[TestCase]) -> None:
        """Add test cases for evaluation."""
        self.test_cases.extend(test_cases)

    def retrieve_documents(self, query: str, n_results: int = 5) -> List[Document]:
        """Simple retrieval function (keyword-based for demo)."""
        query_lower = query.lower()
        scored_docs = []

        for doc in self.documents:
            score = sum(
                1
                for word in query_lower.split()
                if word in doc.content.lower() or word in doc.title.lower()
            )
            if score > 0:
                scored_docs.append((score, doc))

        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [doc for _, doc in scored_docs[:n_results]]

    def generate_answer(self, question: str, context_docs: List[Document]) -> str:
        """Generate answer using retrieved context."""
        if not context_docs:
            return "No relevant documents found."

        context = "\n\n".join([f"{doc.title}: {doc.content}" for doc in context_docs])

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant. Use the provided context to answer questions accurately and concisely.",
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question}",
                    },
                ],
                max_tokens=400,
                temperature=0.7,
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {str(e)}"

    def evaluate_retrieval(
        self, test_case: TestCase, retrieved_docs: List[Document]
    ) -> Tuple[float, float, float]:
        """Evaluate retrieval performance using precision, recall, and F1."""
        retrieved_doc_ids = set(doc.id for doc in retrieved_docs)
        relevant_doc_ids = set(test_case.relevant_doc_ids)

        if not retrieved_doc_ids:
            return 0.0, 0.0, 0.0

        true_positives = len(retrieved_doc_ids.intersection(relevant_doc_ids))

        precision = (
            true_positives / len(retrieved_doc_ids) if retrieved_doc_ids else 0.0
        )
        recall = true_positives / len(relevant_doc_ids) if relevant_doc_ids else 0.0
        f1 = (
            2 * (precision * recall) / (precision + recall)
            if (precision + recall) > 0
            else 0.0
        )

        return precision, recall, f1

    def evaluate_answer_quality(
        self,
        question: str,
        generated_answer: str,
        expected_answer: str,
        context_docs: List[Document],
    ) -> Tuple[float, float, float]:
        """Evaluate answer quality using LLM-based evaluation."""
        try:
            # Relevance evaluation
            relevance_prompt = f"""
            Question: {question}
            Generated Answer: {generated_answer}
            
            Rate the relevance of the generated answer to the question on a scale of 1-5:
            1 - Not relevant at all
            2 - Slightly relevant
            3 - Moderately relevant
            4 - Very relevant
            5 - Perfectly relevant
            
            Respond with only a number (1-5).
            """

            relevance_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": relevance_prompt}],
                max_tokens=10,
                temperature=0.0,
            )

            relevance_score = (
                float(relevance_response.choices[0].message.content.strip()) / 5.0
            )

            # Faithfulness evaluation (how well the answer is grounded in the context)
            context_text = "\n".join([doc.content for doc in context_docs])
            faithfulness_prompt = f"""
            Context: {context_text}
            Generated Answer: {generated_answer}
            
            Rate how well the generated answer is supported by the provided context on a scale of 1-5:
            1 - Not supported at all, contains hallucinations
            2 - Slightly supported
            3 - Moderately supported
            4 - Well supported
            5 - Perfectly supported by the context
            
            Respond with only a number (1-5).
            """

            faithfulness_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": faithfulness_prompt}],
                max_tokens=10,
                temperature=0.0,
            )

            faithfulness_score = (
                float(faithfulness_response.choices[0].message.content.strip()) / 5.0
            )

            # Completeness evaluation
            completeness_prompt = f"""
            Question: {question}
            Expected Answer: {expected_answer}
            Generated Answer: {generated_answer}
            
            Rate how complete the generated answer is compared to the expected answer on a scale of 1-5:
            1 - Missing most important information
            2 - Missing some important information
            3 - Covers main points but lacks detail
            4 - Mostly complete
            5 - Comprehensive and complete
            
            Respond with only a number (1-5).
            """

            completeness_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": completeness_prompt}],
                max_tokens=10,
                temperature=0.0,
            )

            completeness_score = (
                float(completeness_response.choices[0].message.content.strip()) / 5.0
            )

            return relevance_score, faithfulness_score, completeness_score

        except Exception as e:
            console.print(f"[red]Error in answer evaluation: {str(e)}[/red]")
            return 0.5, 0.5, 0.5  # Default neutral scores

    def evaluate_test_case(self, test_case: TestCase) -> EvaluationMetrics:
        """Evaluate a single test case."""
        start_time = time.time()

        # Retrieve documents
        retrieved_docs = self.retrieve_documents(test_case.question)

        # Generate answer
        generated_answer = self.generate_answer(test_case.question, retrieved_docs)

        end_time = time.time()
        response_time = end_time - start_time

        # Evaluate retrieval
        precision, recall, f1 = self.evaluate_retrieval(test_case, retrieved_docs)

        # Evaluate answer quality
        relevance, faithfulness, completeness = self.evaluate_answer_quality(
            test_case.question,
            generated_answer,
            test_case.expected_answer,
            retrieved_docs,
        )

        return EvaluationMetrics(
            retrieval_precision=precision,
            retrieval_recall=recall,
            retrieval_f1=f1,
            answer_relevance=relevance,
            answer_faithfulness=faithfulness,
            answer_completeness=completeness,
            response_time=response_time,
        )

    def run_evaluation(self) -> Dict[str, Any]:
        """Run evaluation on all test cases."""
        results = []

        console.print(
            f"[yellow]Running evaluation on {len(self.test_cases)} test cases...[/yellow]"
        )

        for i, test_case in enumerate(self.test_cases, 1):
            console.print(
                f"[blue]Evaluating test case {i}/{len(self.test_cases)}: {test_case.id}[/blue]"
            )

            metrics = self.evaluate_test_case(test_case)
            results.append(
                {
                    "test_case_id": test_case.id,
                    "question": test_case.question,
                    "metrics": metrics,
                }
            )

        # Calculate average metrics
        avg_metrics = self.calculate_average_metrics(results)

        return {
            "individual_results": results,
            "average_metrics": avg_metrics,
            "total_test_cases": len(self.test_cases),
        }

    def calculate_average_metrics(
        self, results: List[Dict[str, Any]]
    ) -> EvaluationMetrics:
        """Calculate average metrics across all test cases."""
        if not results:
            return EvaluationMetrics()

        total_metrics = EvaluationMetrics()

        for result in results:
            metrics = result["metrics"]
            total_metrics.retrieval_precision += metrics.retrieval_precision
            total_metrics.retrieval_recall += metrics.retrieval_recall
            total_metrics.retrieval_f1 += metrics.retrieval_f1
            total_metrics.answer_relevance += metrics.answer_relevance
            total_metrics.answer_faithfulness += metrics.answer_faithfulness
            total_metrics.answer_completeness += metrics.answer_completeness
            total_metrics.response_time += metrics.response_time

        n = len(results)
        return EvaluationMetrics(
            retrieval_precision=total_metrics.retrieval_precision / n,
            retrieval_recall=total_metrics.retrieval_recall / n,
            retrieval_f1=total_metrics.retrieval_f1 / n,
            answer_relevance=total_metrics.answer_relevance / n,
            answer_faithfulness=total_metrics.answer_faithfulness / n,
            answer_completeness=total_metrics.answer_completeness / n,
            response_time=total_metrics.response_time / n,
        )


def create_sample_evaluation_data() -> Tuple[List[Document], List[TestCase]]:
    """Create sample documents and test cases for evaluation."""
    documents = [
        Document(
            id="doc_1",
            title="Python Basics",
            content="Python is a high-level, interpreted programming language created by Guido van Rossum. It emphasizes code readability and uses indentation to define code blocks.",
        ),
        Document(
            id="doc_2",
            title="Python Data Types",
            content="Python has several built-in data types including integers, floats, strings, lists, tuples, dictionaries, and sets. Each type has specific methods and use cases.",
        ),
        Document(
            id="doc_3",
            title="Python Functions",
            content="Functions in Python are defined using the 'def' keyword. They can accept parameters, return values, and support features like default arguments and variable-length arguments.",
        ),
        Document(
            id="doc_4",
            title="Python Modules",
            content="Python modules are files containing Python code that can be imported and reused. The standard library includes many useful modules like os, sys, json, and datetime.",
        ),
    ]

    test_cases = [
        TestCase(
            id="test_1",
            question="Who created Python?",
            expected_answer="Python was created by Guido van Rossum.",
            relevant_doc_ids=["doc_1"],
        ),
        TestCase(
            id="test_2",
            question="What are the main data types in Python?",
            expected_answer="Python's main built-in data types include integers, floats, strings, lists, tuples, dictionaries, and sets.",
            relevant_doc_ids=["doc_2"],
        ),
        TestCase(
            id="test_3",
            question="How do you define a function in Python?",
            expected_answer="Functions in Python are defined using the 'def' keyword followed by the function name and parameters.",
            relevant_doc_ids=["doc_3"],
        ),
    ]

    return documents, test_cases


def display_evaluation_results(results: Dict[str, Any]) -> None:
    """Display evaluation results in a formatted table."""
    avg_metrics = results["average_metrics"]

    # Create summary table
    table = Table(title="RAG System Evaluation Results")
    table.add_column("Metric", style="cyan")
    table.add_column("Score", style="green")
    table.add_column("Description", style="yellow")

    table.add_row(
        "Retrieval Precision",
        f"{avg_metrics.retrieval_precision:.3f}",
        "Accuracy of retrieved documents",
    )
    table.add_row(
        "Retrieval Recall",
        f"{avg_metrics.retrieval_recall:.3f}",
        "Coverage of relevant documents",
    )
    table.add_row(
        "Retrieval F1",
        f"{avg_metrics.retrieval_f1:.3f}",
        "Harmonic mean of precision and recall",
    )
    table.add_row(
        "Answer Relevance",
        f"{avg_metrics.answer_relevance:.3f}",
        "How relevant the answer is to the question",
    )
    table.add_row(
        "Answer Faithfulness",
        f"{avg_metrics.answer_faithfulness:.3f}",
        "How well the answer is grounded in context",
    )
    table.add_row(
        "Answer Completeness",
        f"{avg_metrics.answer_completeness:.3f}",
        "How complete the answer is",
    )
    table.add_row(
        "Avg Response Time",
        f"{avg_metrics.response_time:.3f}s",
        "Average time to generate response",
    )

    console.print(table)


def main():
    """Main function to run RAG evaluation."""
    console.print(
        Panel.fit(
            "[bold blue]006 - RAG System Evaluation[/bold blue]\n"
            "Comprehensive evaluation of RAG system performance.\n"
            "Evaluates both retrieval and generation quality.",
            border_style="blue",
        )
    )

    # Initialize evaluator
    evaluator = RAGEvaluator()

    # Load sample data
    documents, test_cases = create_sample_evaluation_data()
    evaluator.add_documents(documents)
    evaluator.add_test_cases(test_cases)

    console.print(
        f"[green]Loaded {len(documents)} documents and {len(test_cases)} test cases[/green]"
    )

    if Confirm.ask("Run comprehensive evaluation?", default=True):
        # Run evaluation
        results = evaluator.run_evaluation()

        # Display results
        console.print("\n")
        display_evaluation_results(results)

        # Optionally save results
        if Confirm.ask("\nSave detailed results to JSON file?", default=False):
            filename = "rag_evaluation_results.json"
            # Convert metrics to dict for JSON serialization
            json_results = {
                "individual_results": [
                    {
                        "test_case_id": r["test_case_id"],
                        "question": r["question"],
                        "metrics": {
                            "retrieval_precision": r["metrics"].retrieval_precision,
                            "retrieval_recall": r["metrics"].retrieval_recall,
                            "retrieval_f1": r["metrics"].retrieval_f1,
                            "answer_relevance": r["metrics"].answer_relevance,
                            "answer_faithfulness": r["metrics"].answer_faithfulness,
                            "answer_completeness": r["metrics"].answer_completeness,
                            "response_time": r["metrics"].response_time,
                        },
                    }
                    for r in results["individual_results"]
                ],
                "average_metrics": {
                    "retrieval_precision": results[
                        "average_metrics"
                    ].retrieval_precision,
                    "retrieval_recall": results["average_metrics"].retrieval_recall,
                    "retrieval_f1": results["average_metrics"].retrieval_f1,
                    "answer_relevance": results["average_metrics"].answer_relevance,
                    "answer_faithfulness": results[
                        "average_metrics"
                    ].answer_faithfulness,
                    "answer_completeness": results[
                        "average_metrics"
                    ].answer_completeness,
                    "response_time": results["average_metrics"].response_time,
                },
                "total_test_cases": results["total_test_cases"],
            }

            with open(filename, "w") as f:
                json.dump(json_results, f, indent=2)

            console.print(f"[green]Results saved to {filename}[/green]")


if __name__ == "__main__":
    main()
