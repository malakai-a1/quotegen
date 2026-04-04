"""Quote loading and filtering logic."""

import random
from typing import Optional
from .storage import load_all_quotes


def get_random_quote(
    category: Optional[str] = None,
    author: Optional[str] = None
) -> Optional[dict]:
    """
    Get a random quote, optionally filtered by category and/or author.

    Args:
        category: Filter by category (case-insensitive)
        author: Filter by author (case-insensitive, partial match)

    Returns:
        A quote dict with 'text', 'author', and 'category' keys,
        or None if no matching quotes found.
    """
    quotes = load_all_quotes()

    # Filter by category if specified
    if category:
        category_lower = category.lower()
        quotes = [
            q for q in quotes
            if q.get("category", "").lower() == category_lower
        ]

    # Filter by author if specified
    if author:
        author_lower = author.lower()
        quotes = [
            q for q in quotes
            if author_lower in q.get("author", "").lower()
        ]

    if not quotes:
        return None

    return random.choice(quotes)


def search_quotes(query: str) -> list[dict]:
    """
    Search quotes by text content.

    Args:
        query: Search string to match in quote text

    Returns:
        List of matching quotes
    """
    quotes = load_all_quotes()
    query_lower = query.lower()

    return [
        q for q in quotes
        if query_lower in q.get("text", "").lower()
    ]


def format_quote(quote: dict, style: str = "default") -> str:
    """
    Format a quote for display.

    Args:
        quote: Quote dict with 'text' and 'author'
        style: Output style ('default', 'minimal', 'oneline')

    Returns:
        Formatted quote string
    """
    text = quote.get("text", "")
    author = quote.get("author", "Unknown")

    if style == "minimal":
        return f'"{text}" — {author}'
    elif style == "oneline":
        return f'{text} — {author}'
    else:
        return f'"{text}"\n\n— {author}'