"""
001 - Without Retrieval: Basic Q&A System
This example demonstrates a simple question-answering system using OpenAI's GPT model
without any retrieval augmentation. The model relies solely on its training data.
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize rich console for pretty output
console = Console()


def ask_question_without_retrieval(question: str) -> str:
    """
    Ask a question using OpenAI's GPT model without any retrieval augmentation.

    Args:
        question (str): The user's question

    Returns:
        str: The model's response
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant. Answer questions based on your training data.",
                },
                {"role": "user", "content": question},
            ],
            max_tokens=500,
            temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Main function to run the interactive Q&A system."""
    console.print(
        Panel.fit(
            "[bold blue]001 - Basic Q&A System (Without Retrieval)[/bold blue]\n"
            "Ask questions and get answers based solely on the model's training data.\n"
            "Type 'quit' to exit.",
            border_style="blue",
        )
    )

    while True:
        # Get user question
        question = Prompt.ask("\n[bold green]Your question[/bold green]")

        if question.lower() in ["quit", "exit", "q"]:
            console.print("[bold red]Goodbye![/bold red]")
            break

        # Get and display answer
        console.print("\n[bold yellow]Thinking...[/bold yellow]")
        answer = ask_question_without_retrieval(question)

        console.print(
            Panel(answer, title="[bold blue]Answer[/bold blue]", border_style="green")
        )


if __name__ == "__main__":
    main()
