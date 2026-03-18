"""CLI entry point for quotegen."""

import click
import pyperclip
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .quotes import get_random_quote, format_quote
from .storage import (
    save_favorite,
    load_favorites,
    get_categories,
    get_authors,
    add_user_quote,
)


console = Console()


@click.group(invoke_without_command=True)
@click.option("--category", "-c", help="Filter by category")
@click.option("--author", "-a", help="Filter by author (partial match)")
@click.option("--save", "-s", is_flag=True, help="Save the quote to favorites")
@click.option("--copy", is_flag=True, help="Copy the quote to clipboard")
@click.option("--list-categories", is_flag=True, help="List all available categories")
@click.option("--list-authors", is_flag=True, help="List all available authors")
@click.pass_context
def main(ctx, category, author, save, copy, list_categories, list_authors):
    """QuoteGen - A command line quote generator.

    Get inspired with random quotes from famous people throughout history.
    """
    # Handle list commands
    if list_categories:
        show_categories()
        return

    if list_authors:
        show_authors()
        return

    # If no subcommand, show a random quote
    if ctx.invoked_subcommand is None:
        show_quote(category=category, author=author, save=save, copy=copy)


@main.command()
@click.argument("text")
@click.argument("author")
@click.option("--category", "-c", default="user", help="Category for the quote")
def add(text, author, category):
    """Add a new user-defined quote.

    TEXT: The quote text
    AUTHOR: The author of the quote
    """
    add_user_quote(text, author, category)
    console.print(Panel(
        f'"{text}"\n\n— {author}',
        title="Quote Added",
        border_style="green"
    ))
    console.print(f"[dim]Category: {category}[/dim]")


@main.command()
@click.option("--category", "-c", help="Filter by category")
@click.option("--author", "-a", help="Filter by author")
def fav(category, author):
    """Show saved favorite quotes."""
    favorites = load_favorites()

    if not favorites:
        console.print("[yellow]No favorites saved yet.[/yellow]")
        console.print("[dim]Use --save with a quote to add it to favorites.[/dim]")
        return

    # Filter if requested
    if category:
        category_lower = category.lower()
        favorites = [
            f for f in favorites
            if f.get("category", "").lower() == category_lower
        ]

    if author:
        author_lower = author.lower()
        favorites = [
            f for f in favorites
            if author_lower in f.get("author", "").lower()
        ]

    if not favorites:
        console.print("[yellow]No favorites match the specified filters.[/yellow]")
        return

    table = Table(title="Favorite Quotes", show_header=True, header_style="bold cyan")
    table.add_column("#", style="dim", width=4)
    table.add_column("Quote", width=50)
    table.add_column("Author", width=15)
    table.add_column("Category", width=12)

    for i, quote in enumerate(favorites, 1):
        table.add_row(
            str(i),
            quote.get("text", "")[:47] + "..." if len(quote.get("text", "")) > 50 else quote.get("text", ""),
            quote.get("author", "Unknown"),
            quote.get("category", "")
        )

    console.print(table)


def show_quote(category=None, author=None, save=False, copy=False):
    """Display a random quote."""
    quote = get_random_quote(category=category, author=author)

    if not quote:
        if category and author:
            console.print(f"[red]No quotes found for category '{category}' and author '{author}'.[/red]")
        elif category:
            console.print(f"[red]No quotes found for category '{category}'.[/red]")
        else:
            console.print(f"[red]No quotes found for author '{author}'.[/red]")
        console.print("[dim]Try --list-categories or --list-authors to see available options.[/dim]")
        raise SystemExit(1)

    # Display the quote
    text = quote.get("text", "")
    author_name = quote.get("author", "Unknown")
    category_name = quote.get("category", "")

    panel = Panel(
        f'[italic]"{text}"[/italic]\n\n— [bold]{author_name}[/bold]',
        title="Quote",
        subtitle=category_name,
        border_style="blue"
    )
    console.print(panel)

    # Save to favorites if requested
    if save:
        if save_favorite(quote):
            console.print("[green]✓ Quote saved to favorites![/green]")
        else:
            console.print("[yellow]Quote already in favorites.[/yellow]")

    # Copy to clipboard if requested
    if copy:
        try:
            formatted = format_quote(quote, style="minimal")
            pyperclip.copy(formatted)
            console.print("[green]✓ Quote copied to clipboard![/green]")
        except Exception:
            console.print("[red]Could not copy to clipboard.[/red]")


def show_categories():
    """Display all available categories."""
    categories = get_categories()

    if not categories:
        console.print("[yellow]No categories available.[/yellow]")
        return

    console.print(Panel(
        "\n".join(f"• {cat}" for cat in categories),
        title="Available Categories",
        border_style="cyan"
    ))


def show_authors():
    """Display all available authors."""
    authors = get_authors()

    if not authors:
        console.print("[yellow]No authors available.[/yellow]")
        return

    # Display in columns for better readability
    table = Table(title="Available Authors", show_header=False)
    columns = 4
    for _ in range(columns):
        table.add_column()

    # Pad authors list to make it divisible by columns
    padded = authors + [""] * (columns - len(authors) % columns) if len(authors) % columns else authors
    rows = [padded[i::columns] for i in range(columns)]

    for row in zip(*rows):
        table.add_row(*row)

    console.print(table)


if __name__ == "__main__":
    main()