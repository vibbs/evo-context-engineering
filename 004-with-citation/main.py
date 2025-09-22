"""
004 - With Citation
This example demonstrates a RAG system that provides citations and source attribution
for generated answers, enabling transparency and verification of information.
"""

import os
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from pydantic import BaseModel

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize rich console
console = Console()


class CitedDocument(BaseModel):
    """Document model with citation information."""

    id: str
    content: str
    title: str
    author: Optional[str] = None
    source: Optional[str] = None
    url: Optional[str] = None
    date: Optional[str] = None
    metadata: Dict[str, Any] = {}


class Citation(BaseModel):
    """Citation model for source attribution."""

    document_id: str
    title: str
    author: Optional[str] = None
    source: Optional[str] = None
    url: Optional[str] = None
    relevant_excerpt: str


class CitationRAGSystem:
    """RAG system with citation capabilities."""

    def __init__(self):
        self.documents: List[CitedDocument] = []

    def add_document(self, document: CitedDocument) -> None:
        """Add a document to the knowledge base."""
        self.documents.append(document)
        console.print(f"[green]Added document: {document.title}[/green]")

    def retrieve_documents(self, query: str, n_results: int = 3) -> List[CitedDocument]:
        """Retrieve relevant documents based on the query."""
        query_lower = query.lower()
        scored_docs = []

        for doc in self.documents:
            # Simple keyword-based scoring
            content_score = sum(
                1 for word in query_lower.split() if word in doc.content.lower()
            )
            title_score = (
                sum(1 for word in query_lower.split() if word in doc.title.lower()) * 2
            )  # Title matches weighted more

            total_score = content_score + title_score
            if total_score > 0:
                scored_docs.append((total_score, doc))

        # Sort by score and return top results
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [doc for _, doc in scored_docs[:n_results]]

    def generate_answer_with_citations(
        self, question: str, context_docs: List[CitedDocument]
    ) -> tuple[str, List[Citation]]:
        """Generate answer with citations."""
        # Prepare context with document references
        context_parts = []
        for i, doc in enumerate(context_docs, 1):
            context_parts.append(f"[Source {i}] {doc.title}: {doc.content}")

        context = "\n\n".join(context_parts)

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful assistant that provides accurate answers with proper citations. "
                            "When using information from the provided sources, reference them as [Source X] "
                            "where X is the source number. Always cite your sources when making claims."
                        ),
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question}\n\n"
                        f"Please provide a comprehensive answer with proper citations in the format [Source X].",
                    },
                ],
                max_tokens=600,
                temperature=0.7,
            )

            answer = response.choices[0].message.content

            # Create citations for the documents used
            citations = []
            for doc in context_docs:
                # Extract relevant excerpt (first 100 chars for demo)
                excerpt = (
                    doc.content[:100] + "..." if len(doc.content) > 100 else doc.content
                )

                citation = Citation(
                    document_id=doc.id,
                    title=doc.title,
                    author=doc.author,
                    source=doc.source,
                    url=doc.url,
                    relevant_excerpt=excerpt,
                )
                citations.append(citation)

            return answer, citations

        except Exception as e:
            return f"Error generating answer: {str(e)}", []

    def ask_question(self, question: str) -> tuple[str, List[Citation]]:
        """Complete RAG pipeline with citations."""
        relevant_docs = self.retrieve_documents(question)

        if not relevant_docs:
            return "No relevant documents found in the knowledge base.", []

        return self.generate_answer_with_citations(question, relevant_docs)


def load_sample_documents() -> List[CitedDocument]:
    """Load sample documents with proper citation metadata."""
    return [
        CitedDocument(
            id="doc_1",
            content="Python is a high-level, interpreted programming language with dynamic semantics. Its high-level built-in data structures, combined with dynamic typing and dynamic binding, make it very attractive for Rapid Application Development, as well as for use as a scripting or glue language to connect existing components together.",
            title="Python Programming Language Overview",
            author="Python Software Foundation",
            source="Python.org Documentation",
            url="https://www.python.org/doc/essays/blurb/",
            date="2023",
        ),
        CitedDocument(
            id="doc_2",
            content="Retrieval-Augmented Generation (RAG) is a technique that combines information retrieval with text generation. It works by first retrieving relevant documents from a knowledge base, then using those documents as context to generate more accurate and informative responses.",
            title="Understanding RAG Systems",
            author="AI Research Team",
            source="AI Technology Review",
            url="https://example.com/rag-systems",
            date="2024",
        ),
        CitedDocument(
            id="doc_3",
            content="Vector databases are specialized databases designed to store and query high-dimensional vector data efficiently. They are particularly useful for similarity search, recommendation systems, and retrieval-augmented generation applications.",
            title="Vector Databases in AI Applications",
            author="Dr. Jane Smith",
            source="Database Technology Journal",
            url="https://example.com/vector-databases",
            date="2024",
        ),
        CitedDocument(
            id="doc_4",
            content="Large Language Models (LLMs) are neural networks with billions of parameters trained on vast amounts of text data. They can perform various natural language processing tasks including text generation, question answering, and language translation.",
            title="Large Language Models: A Comprehensive Guide",
            author="OpenAI Research",
            source="AI Research Quarterly",
            url="https://example.com/llm-guide",
            date="2024",
        ),
    ]


def format_citations(citations: List[Citation]) -> str:
    """Format citations for display."""
    if not citations:
        return "No citations available."

    citation_text = "\n[bold blue]Citations:[/bold blue]\n"
    for i, citation in enumerate(citations, 1):
        citation_text += f"\n[Source {i}] {citation.title}"
        if citation.author:
            citation_text += f" by {citation.author}"
        if citation.source:
            citation_text += f" ({citation.source})"
        if citation.url:
            citation_text += f"\n    URL: {citation.url}"
        citation_text += f"\n    Excerpt: {citation.relevant_excerpt}\n"

    return citation_text


def main():
    """Main function to run the citation-enabled RAG system."""
    console.print(
        Panel.fit(
            "[bold blue]004 - RAG System with Citations[/bold blue]\n"
            "Ask questions and get answers with proper source attribution.\n"
            "Type 'quit' to exit.",
            border_style="blue",
        )
    )

    # Initialize RAG system with citations
    rag_system = CitationRAGSystem()

    # Load sample documents
    console.print("[yellow]Loading sample documents...[/yellow]")
    sample_docs = load_sample_documents()

    for doc in sample_docs:
        rag_system.add_document(doc)

    console.print(
        f"[green]Loaded {len(sample_docs)} documents with citation metadata[/green]"
    )

    while True:
        # Get user question
        question = Prompt.ask("\n[bold green]Your question[/bold green]")

        if question.lower() in ["quit", "exit", "q"]:
            console.print("[bold red]Goodbye![/bold red]")
            break

        # Get answer with citations
        console.print(
            "\n[bold yellow]Generating answer with citations...[/bold yellow]"
        )
        answer, citations = rag_system.ask_question(question)

        # Display answer
        console.print(
            Panel(answer, title="[bold blue]Answer[/bold blue]", border_style="green")
        )

        # Display citations
        if citations:
            citation_text = format_citations(citations)
            console.print(
                Panel(
                    citation_text,
                    title="[bold blue]Sources[/bold blue]",
                    border_style="yellow",
                )
            )


if __name__ == "__main__":
    main()
