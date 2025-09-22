"""
005 - Lost in the Middle
This example demonstrates the "Lost in the Middle" problem in RAG systems,
where information placed in the middle of long contexts gets ignored by LLMs.
Includes strategies to mitigate this issue.
"""

import os
import random
from typing import List, Dict, Any
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from pydantic import BaseModel

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize rich console
console = Console()


class Document(BaseModel):
    """Document model with position tracking."""

    id: str
    content: str
    title: str
    relevance_score: float = 0.0
    position_in_context: int = 0


class LostInMiddleRAG:
    """RAG system that demonstrates and mitigates the 'Lost in the Middle' problem."""

    def __init__(self):
        self.documents: List[Document] = []

    def add_documents(self, documents: List[Document]) -> None:
        """Add documents to the knowledge base."""
        self.documents.extend(documents)
        console.print(f"[green]Added {len(documents)} documents[/green]")

    def retrieve_documents(self, query: str, n_results: int = 10) -> List[Document]:
        """Retrieve documents and assign relevance scores."""
        query_lower = query.lower()
        scored_docs = []

        for doc in self.documents:
            # Calculate relevance score based on keyword matching
            score = sum(
                2 if word in doc.title.lower() else 1
                for word in query_lower.split()
                if word in doc.content.lower() or word in doc.title.lower()
            )

            if score > 0:
                doc.relevance_score = score
                scored_docs.append(doc)

        # Sort by relevance score
        scored_docs.sort(key=lambda x: x.relevance_score, reverse=True)
        return scored_docs[:n_results]

    def create_context_naive(self, documents: List[Document]) -> str:
        """Create context by simply concatenating documents (naive approach)."""
        context_parts = []
        for i, doc in enumerate(documents):
            doc.position_in_context = i + 1
            context_parts.append(f"Document {i+1}: {doc.title}\n{doc.content}")

        return "\n\n".join(context_parts)

    def create_context_optimized(self, documents: List[Document]) -> str:
        """Create context with strategic positioning to avoid 'lost in middle'."""
        if len(documents) <= 2:
            return self.create_context_naive(documents)

        # Strategy: Place most relevant docs at beginning and end
        # Less relevant docs in the middle
        high_relevance = documents[:2]  # Top 2 most relevant
        middle_docs = documents[2:-1] if len(documents) > 3 else []
        end_doc = [documents[-1]] if len(documents) > 2 else []

        # Arrange as: high_relevance + middle_docs + end_doc
        arranged_docs = high_relevance + middle_docs + end_doc

        context_parts = []
        for i, doc in enumerate(arranged_docs):
            doc.position_in_context = i + 1
            context_parts.append(f"Document {i+1}: {doc.title}\n{doc.content}")

        return "\n\n".join(context_parts)

    def create_context_summary_first(self, documents: List[Document]) -> str:
        """Create context with summary-first approach."""
        # Create a summary of all documents first
        doc_summaries = []
        for doc in documents:
            # Simple summary (first sentence or truncated content)
            summary = (
                doc.content.split(".")[0] + "."
                if "." in doc.content
                else doc.content[:100] + "..."
            )
            doc_summaries.append(f"- {doc.title}: {summary}")

        summary_section = "SUMMARY OF AVAILABLE DOCUMENTS:\n" + "\n".join(doc_summaries)

        # Then add full documents
        full_docs = []
        for i, doc in enumerate(documents):
            doc.position_in_context = i + 1
            full_docs.append(f"FULL DOCUMENT {i+1}: {doc.title}\n{doc.content}")

        return summary_section + "\n\n" + "\n\n".join(full_docs)

    def generate_answer(self, question: str, context: str, method: str) -> str:
        """Generate answer using the provided context."""
        try:
            system_prompt = (
                "You are a helpful assistant. Use the provided context to answer the user's question. "
                "Pay attention to ALL documents provided, not just the first and last ones. "
                "If information is found in multiple documents, mention that."
            )

            if method == "summary_first":
                system_prompt += (
                    " A summary is provided first, followed by full documents."
                )

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question}",
                    },
                ],
                max_tokens=600,
                temperature=0.7,
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error generating answer: {str(e)}"

    def demonstrate_lost_in_middle(
        self, question: str, documents: List[Document]
    ) -> Dict[str, Any]:
        """Demonstrate the lost in middle problem with different strategies."""
        results = {}

        # Method 1: Naive concatenation
        console.print("[yellow]Testing naive concatenation...[/yellow]")
        context_naive = self.create_context_naive(documents.copy())
        answer_naive = self.generate_answer(question, context_naive, "naive")
        results["naive"] = {
            "answer": answer_naive,
            "context_length": len(context_naive),
            "method": "Naive concatenation",
        }

        # Method 2: Strategic positioning
        console.print("[yellow]Testing strategic positioning...[/yellow]")
        context_optimized = self.create_context_optimized(documents.copy())
        answer_optimized = self.generate_answer(
            question, context_optimized, "optimized"
        )
        results["optimized"] = {
            "answer": answer_optimized,
            "context_length": len(context_optimized),
            "method": "Strategic positioning (important docs at start/end)",
        }

        # Method 3: Summary first
        console.print("[yellow]Testing summary-first approach...[/yellow]")
        context_summary = self.create_context_summary_first(documents.copy())
        answer_summary = self.generate_answer(
            question, context_summary, "summary_first"
        )
        results["summary_first"] = {
            "answer": answer_summary,
            "context_length": len(context_summary),
            "method": "Summary-first approach",
        }

        return results


def create_test_documents() -> List[Document]:
    """Create test documents to demonstrate the lost in middle problem."""
    documents = [
        Document(
            id="doc_1",
            title="Python Basics",
            content="Python is a high-level programming language. It supports multiple programming paradigms including procedural, object-oriented, and functional programming.",
        ),
        Document(
            id="doc_2",
            title="Data Structures in Python",
            content="Python provides built-in data structures like lists, dictionaries, sets, and tuples. These are essential for organizing and manipulating data efficiently.",
        ),
        Document(
            id="doc_3",
            title="Critical Information About Python Performance",
            content="IMPORTANT: Python's Global Interpreter Lock (GIL) prevents true multi-threading for CPU-bound tasks. This is a crucial limitation that affects performance in multi-threaded applications.",
        ),
        Document(
            id="doc_4",
            title="Python Web Frameworks",
            content="Popular Python web frameworks include Django, Flask, and FastAPI. Each has its own strengths and use cases for web development.",
        ),
        Document(
            id="doc_5",
            title="Python Libraries",
            content="Python has extensive library support including NumPy for numerical computing, Pandas for data analysis, and Requests for HTTP operations.",
        ),
        Document(
            id="doc_6",
            title="Python Testing",
            content="Python supports various testing frameworks including unittest, pytest, and doctest. Testing is crucial for maintaining code quality.",
        ),
        Document(
            id="doc_7",
            title="Python Deployment",
            content="Python applications can be deployed using various methods including Docker containers, virtual environments, and cloud platforms.",
        ),
    ]

    return documents


def main():
    """Main function to demonstrate the lost in middle problem."""
    console.print(
        Panel.fit(
            "[bold blue]005 - Lost in the Middle Problem[/bold blue]\n"
            "Demonstrates how information in the middle of long contexts gets ignored.\n"
            "Type 'quit' to exit.",
            border_style="blue",
        )
    )

    # Initialize system
    rag_system = LostInMiddleRAG()

    # Load test documents
    documents = create_test_documents()
    rag_system.add_documents(documents)

    # Shuffle documents to randomize positions
    random.shuffle(documents)

    console.print(f"[green]Loaded {len(documents)} documents (shuffled order)[/green]")
    console.print(
        "[yellow]Note: Document 3 contains CRITICAL information about Python's GIL[/yellow]"
    )

    while True:
        question = Prompt.ask(
            "\n[bold green]Your question (try asking about Python's threading limitations)[/bold green]"
        )

        if question.lower() in ["quit", "exit", "q"]:
            console.print("[bold red]Goodbye![/bold red]")
            break

        # Retrieve relevant documents
        relevant_docs = rag_system.retrieve_documents(question, n_results=7)

        console.print(f"\n[blue]Retrieved {len(relevant_docs)} documents[/blue]")

        # Ask if user wants to see the demonstration
        if Confirm.ask("Run comparison of different context strategies?", default=True):
            console.print(
                "\n[bold yellow]Comparing different context strategies...[/bold yellow]"
            )

            results = rag_system.demonstrate_lost_in_middle(question, relevant_docs)

            # Display results
            for method, result in results.items():
                console.print(
                    Panel(
                        f"Method: {result['method']}\n"
                        f"Context Length: {result['context_length']} chars\n\n"
                        f"Answer: {result['answer']}",
                        title=f"[bold blue]{method.title()}[/bold blue]",
                        border_style="green",
                    )
                )
                console.print()


if __name__ == "__main__":
    main()
