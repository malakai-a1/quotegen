"""File handling for quotes and favorites."""

import json
from importlib import resources
from pathlib import Path


def get_data_dir() -> Path:
    """Get the data directory for storing user data."""
    # Use user's home directory for persistent storage
    home_data = Path.home() / ".quotegen"
    home_data.mkdir(exist_ok=True)
    return home_data


def _load_package_json(filename: str) -> dict:
    """Load JSON shipped in ``quote_gen.data`` (works in regular and editable installs)."""
    root = resources.files("quote_gen.data")
    path = root.joinpath(filename)
    if not path.is_file():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_favorites_path() -> Path:
    """Get path to favorites file."""
    return get_data_dir() / "favorites.json"


def get_user_quotes_path() -> Path:
    """Get path to user-defined quotes file."""
    return get_data_dir() / "user_quotes.json"


def load_json_file(path: Path) -> dict:
    """Load a JSON file, returning empty dict if it doesn't exist."""
    if not path.exists():
        return {"quotes": []}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"quotes": []}


def save_json_file(path: Path, data: dict) -> None:
    """Save data to a JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_all_quotes() -> list[dict]:
    """Load all quotes from default and user files."""
    all_quotes = []

    # Load default quotes
    default_data = _load_package_json("default_quotes.json") or {"quotes": []}
    all_quotes.extend(default_data.get("quotes", []))

    # Load user quotes
    user_data = load_json_file(get_user_quotes_path())
    all_quotes.extend(user_data.get("quotes", []))

    return all_quotes


def save_favorite(quote: dict) -> bool:
    """Save a quote to favorites. Returns True if newly added."""
    favorites_path = get_favorites_path()
    favorites = load_json_file(favorites_path)
    quotes = favorites.get("quotes", [])

    # Check if already saved
    quote_key = (quote.get("text", ""), quote.get("author", ""))
    for existing in quotes:
        existing_key = (existing.get("text", ""), existing.get("author", ""))
        if quote_key == existing_key:
            return False

    quotes.append(quote)
    save_json_file(favorites_path, {"quotes": quotes})
    return True


def load_favorites() -> list[dict]:
    """Load all favorite quotes."""
    favorites_data = load_json_file(get_favorites_path())
    return favorites_data.get("quotes", [])


def add_user_quote(text: str, author: str, category: str = "user") -> bool:
    """Add a user-defined quote."""
    user_path = get_user_quotes_path()
    user_data = load_json_file(user_path)
    quotes = user_data.get("quotes", [])

    # Add new quote
    quotes.append({
        "text": text,
        "author": author,
        "category": category
    })

    save_json_file(user_path, {"quotes": quotes})
    return True


def get_categories() -> list[str]:
    """Get list of all available categories."""
    quotes = load_all_quotes()
    categories = set()
    for quote in quotes:
        if "category" in quote:
            categories.add(quote["category"])
    return sorted(categories)


def get_authors() -> list[str]:
    """Get list of all available authors."""
    quotes = load_all_quotes()
    authors = set()
    for quote in quotes:
        if "author" in quote:
            authors.add(quote["author"])
    return sorted(authors)


def load_bible_verses() -> list[dict]:
    """Load all Bible verses."""
    bible_data = _load_package_json("bible_verses.json") or {"verses": []}
    return bible_data.get("verses", [])


def load_quran_verses() -> list[dict]:
    """Load all Quran verses."""
    quran_data = _load_package_json("quran_verses.json") or {"verses": []}
    return quran_data.get("verses", [])


def get_bible_books() -> list[str]:
    """Get list of all Bible books."""
    verses = load_bible_verses()
    books = set()
    for verse in verses:
        if "book" in verse:
            books.add(verse["book"])
    return sorted(books)


def get_quran_surahs() -> list[str]:
    """Get list of all Quran surahs."""
    verses = load_quran_verses()
    surahs = set()
    for verse in verses:
        if "surah" in verse:
            surahs.add(verse["surah"])
    return sorted(surahs)


def get_bible_topics() -> list[str]:
    """Get list of all Bible topics."""
    verses = load_bible_verses()
    topics = set()
    for verse in verses:
        if "topics" in verse:
            topics.update(verse["topics"])
    return sorted(topics)


def get_quran_topics() -> list[str]:
    """Get list of all Quran topics."""
    verses = load_quran_verses()
    topics = set()
    for verse in verses:
        if "topics" in verse:
            topics.update(verse["topics"])
    return sorted(topics)
