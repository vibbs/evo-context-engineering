"""
003 - With PII Handling
This example demonstrates a RAG system with PII (Personally Identifiable Information)
detection and handling capabilities to ensure privacy and compliance.
"""

import os
import re
from typing import List, Dict, Any, Tuple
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


class PIIDetector:
    """Simple PII detection and redaction system."""

    def __init__(self):
        # Define PII patterns
        self.patterns = {
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
            "phone": r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",
            "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
            "credit_card": r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b",
            "name": r"\b[A-Z][a-z]+ [A-Z][a-z]+\b",  # Simple name pattern
        }

    def detect_pii(self, text: str) -> Dict[str, List[str]]:
        """Detect PII in text and return findings."""
        findings = {}

        for pii_type, pattern in self.patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                findings[pii_type] = matches

        return findings

    def redact_pii(self, text: str) -> Tuple[str, Dict[str, List[str]]]:
        """Redact PII from text and return redacted text with findings."""
        findings = self.detect_pii(text)
        redacted_text = text

        for pii_type, pattern in self.patterns.items():
            if pii_type == "email":
                redacted_text = re.sub(pattern, "[EMAIL_REDACTED]", redacted_text)
            elif pii_type == "phone":
                redacted_text = re.sub(pattern, "[PHONE_REDACTED]", redacted_text)
            elif pii_type == "ssn":
                redacted_text = re.sub(pattern, "[SSN_REDACTED]", redacted_text)
            elif pii_type == "credit_card":
                redacted_text = re.sub(pattern, "[CARD_REDACTED]", redacted_text)
            elif pii_type == "name":
                redacted_text = re.sub(pattern, "[NAME_REDACTED]", redacted_text)

        return redacted_text, findings


class Document(BaseModel):
    """Document model with PII handling."""

    content: str
    redacted_content: str = ""
    pii_findings: Dict[str, List[str]] = {}
    metadata: Dict[str, Any] = {}


class PIIAwareRAGSystem:
    """RAG system with PII detection and handling."""

    def __init__(self):
        self.pii_detector = PIIDetector()
        self.documents: List[Document] = []

    def add_document(self, content: str, metadata: Dict[str, Any] = None) -> Document:
        """Add a document with PII detection and redaction."""
        if metadata is None:
            metadata = {}

        # Detect and redact PII
        redacted_content, pii_findings = self.pii_detector.redact_pii(content)

        document = Document(
            content=content,
            redacted_content=redacted_content,
            pii_findings=pii_findings,
            metadata=metadata,
        )

        self.documents.append(document)

        if pii_findings:
            console.print(
                f"[yellow]Warning: PII detected in document: {list(pii_findings.keys())}[/yellow]"
            )

        return document

    def retrieve_documents(self, query: str, n_results: int = 3) -> List[Document]:
        """Simple keyword-based retrieval (in a real system, use embeddings)."""
        query_lower = query.lower()
        scored_docs = []

        for doc in self.documents:
            # Use redacted content for retrieval to avoid exposing PII
            score = sum(
                1
                for word in query_lower.split()
                if word in doc.redacted_content.lower()
            )
            if score > 0:
                scored_docs.append((score, doc))

        # Sort by score and return top results
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [doc for _, doc in scored_docs[:n_results]]

    def generate_answer(self, question: str, context_docs: List[Document]) -> str:
        """Generate answer using redacted content to protect PII."""
        # Check if question contains PII
        question_redacted, question_pii = self.pii_detector.redact_pii(question)

        if question_pii:
            console.print(
                f"[yellow]Warning: PII detected in question: {list(question_pii.keys())}[/yellow]"
            )
            console.print("[yellow]Using redacted version for processing[/yellow]")

        # Use redacted content for context
        context = "\n\n".join([doc.redacted_content for doc in context_docs])

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful assistant that respects privacy. "
                            "Use the provided context to answer questions. "
                            "Never generate or expose personal information like emails, "
                            "phone numbers, SSNs, or other PII."
                        ),
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question_redacted}",
                    },
                ],
                max_tokens=500,
                temperature=0.7,
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error generating answer: {str(e)}"

    def ask_question(self, question: str) -> str:
        """Complete PII-aware RAG pipeline."""
        relevant_docs = self.retrieve_documents(question)

        if not relevant_docs:
            return "No relevant documents found in the knowledge base."

        return self.generate_answer(question, relevant_docs)


def load_sample_documents_with_pii() -> List[str]:
    """Load sample documents that contain PII for demonstration."""
    return [
        "John Smith works at Acme Corp. You can reach him at john.smith@acme.com or call 555-123-4567.",
        "Customer record: Jane Doe, SSN: 123-45-6789, Credit Card: 4532-1234-5678-9012, lives in New York.",
        "Employee handbook states that all personal information including emails and phone numbers must be protected.",
        "Privacy policy: We collect and process personal data including names, addresses, and contact information in accordance with GDPR.",
        "Technical documentation: Use environment variables to store API keys and never hardcode sensitive information.",
    ]


def main():
    """Main function to run the PII-aware RAG system."""
    console.print(
        Panel.fit(
            "[bold blue]003 - RAG System with PII Handling[/bold blue]\n"
            "Ask questions while automatically detecting and protecting PII.\n"
            "Type 'quit' to exit.",
            border_style="blue",
        )
    )

    # Initialize PII-aware RAG system
    rag_system = PIIAwareRAGSystem()

    # Load sample documents with PII
    console.print("[yellow]Loading sample documents with PII...[/yellow]")

    sample_content = load_sample_documents_with_pii()

    console.print(
        Panel.fit(
            "[bold orange3] Sample Documents with PII[/bold orange3]\n"
            f"{chr(10).join(sample_content)}",
            border_style="orange3",
        )
    )

    for i, content in enumerate(sample_content):
        rag_system.add_document(content, {"doc_id": i, "source": "sample"})

    console.print(f"[green]Loaded {len(sample_content)} documents[/green]")

    while True:
        # Get user question
        question = Prompt.ask("\n[bold green]Your question[/bold green]")

        if question.lower() in ["quit", "exit", "q"]:
            console.print("[bold red]Goodbye![/bold red]")
            break

        # Get and display answer
        console.print("\n[bold yellow]Processing with PII protection...[/bold yellow]")
        answer = rag_system.ask_question(question)

        console.print(
            Panel(
                answer,
                title="[bold blue]PII-Protected Answer[/bold blue]",
                border_style="green",
            )
        )


if __name__ == "__main__":
    main()
