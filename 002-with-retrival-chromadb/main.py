"""
002 - With Retrieval using ChromaDB
This example demonstrates a RAG (Retrieval-Augmented Generation) system using ChromaDB
for document storage and retrieval, combined with OpenAI's GPT model for generation.
"""

import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from openai import OpenAI
import chromadb
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from pydantic import BaseModel

# Load environment variables
load_dotenv()

# Initialize OpenAI client and ChromaDB
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# Initialize rich console
console = Console()


class Document(BaseModel):
    """Document model for structured data handling."""

    content: str
    metadata: Dict[str, Any] = {}


class RAGSystem:
    """RAG system using ChromaDB for retrieval and OpenAI for generation."""

    def __init__(self, collection_name: str = "documents"):
        self.collection_name = collection_name
        self.collection = chroma_client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "Document collection for RAG"},
        )

    def add_documents(self, documents: List[Document]) -> None:
        """Add documents to the ChromaDB collection."""
        try:
            for i, doc in enumerate(documents):
                self.collection.add(
                    documents=[doc.content],
                    metadatas=[doc.metadata],
                    ids=[f"doc_{i}_{hash(doc.content)}"],
                )
            console.print(
                f"[green]Added {len(documents)} documents to collection[/green]"
            )
        except Exception as e:
            console.print(f"[red]Error adding documents: {str(e)}[/red]")

    def retrieve_documents(self, query: str, n_results: int = 3) -> List[str]:
        """Retrieve relevant documents based on the query."""
        try:
            results = self.collection.query(query_texts=[query], n_results=n_results)
            return results["documents"][0] if results["documents"] else []
        except Exception as e:
            console.print(f"[red]Error retrieving documents: {str(e)}[/red]")
            return []

    def generate_answer(self, question: str, context_docs: List[str]) -> str:
        """Generate an answer using retrieved context and OpenAI."""
        context = "\n\n".join(context_docs)

        # Choose between strict or soft system prompt
        # to observe how we can ground the responses which are not in the context
        strict_system_prompt = (
            "You are a helpful assistant. Use the following context to answer "
            "the user's question. If the context doesn't contain relevant "
            "information, say so clearly."
        )

        soft_system_prompt = (
            "You are a helpful assistant. Use the following context(if present) to answer "
            "the user's question. If the context doesn't contain relevant "
            "information, try to infer the answer based on your knowledge."
        )

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": soft_system_prompt,
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question}",
                    },
                ],
                max_tokens=500,
                temperature=0.7,
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error generating answer: {str(e)}"

    def ask_question(self, question: str) -> str:
        """Complete RAG pipeline: retrieve + generate."""
        # Retrieve relevant documents
        relevant_docs = self.retrieve_documents(question)

        if not relevant_docs:
            return "No relevant documents found in the knowledge base."

        # Generate answer using retrieved context
        answer = self.generate_answer(question, relevant_docs)

        return answer


def load_sample_documents() -> List[Document]:
    """Load sample documents for demonstration."""
    return [
        Document(
            content="Python is a high-level programming language known for its simplicity and readability. It was created by Guido van Rossum and first released in 1991.",
            metadata={"topic": "programming", "language": "python"},
        ),
        Document(
            content="Machine learning is a subset of artificial intelligence that enables computers to learn and make decisions from data without being explicitly programmed.",
            metadata={"topic": "ai", "field": "machine_learning"},
        ),
        Document(
            content="ChromaDB is an open-source embedding database that makes it easy to build AI applications with embeddings. It provides a simple API for storing and querying embeddings.",
            metadata={"topic": "databases", "type": "vector_database"},
        ),
        Document(
            content="Retrieval-Augmented Generation (RAG) combines information retrieval with text generation to provide more accurate and contextual responses by grounding answers in retrieved documents.",
            metadata={"topic": "ai", "technique": "rag"},
        ),
        # Try uncommenting this document and ask "Who is the current CEO of Twitter?"
        # to see how the model responds when the answer is not in the context
        # Document(
        #     content="Current CEO of twitter is Linda Yaccarino as of 22nd Sept 2025",
        #     metadata={
        #         "topic": "business",
        #         "company": "X (formerly Twitter)",
        #         "date": "22nd Sept 2025",
        #     },
        # ),
    ]


def main():
    """Main function to run the RAG system."""
    console.print(
        Panel.fit(
            "[bold blue]002 - RAG System with ChromaDB[/bold blue]\n"
            "Ask questions and get answers based on retrieved documents.\n"
            "Type 'quit' to exit.",
            border_style="blue",
        )
    )

    # Initialize RAG system
    rag_system = RAGSystem()

    # Check if we should load sample documents
    if Confirm.ask("Load sample documents?", default=True):
        sample_docs = load_sample_documents()
        rag_system.add_documents(sample_docs)

    while True:
        # Get user question
        question = Prompt.ask("\n[bold green]Your question[/bold green]")

        if question.lower() in ["quit", "exit", "q"]:
            console.print("[bold red]Goodbye![/bold red]")
            break

        # Get and display answer
        console.print(
            "\n[bold yellow]Retrieving and generating answer...[/bold yellow]"
        )
        answer = rag_system.ask_question(question)

        console.print(
            Panel(
                answer, title="[bold blue]RAG Answer[/bold blue]", border_style="green"
            )
        )


if __name__ == "__main__":
    main()
