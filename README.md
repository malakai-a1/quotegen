# QuoteGen

A command line quote generator to inspire and motivate you, right from your terminal.

## Features

- 📚 Built-in collection of famous quotes
- 📖 Bible verses with book and topic filtering
- 🕌 Quran verses with surah and topic filtering
- 💾 Save your favorite quotes locally
- ✨ Add your own custom quotes
- 🎨 Beautiful formatted output with Rich
- 📋 Copy quotes to clipboard
- 🔍 Filter by category or author

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/quotegen.git
cd quotegen

# Install in development mode
pip install -e .
```

## Usage

### Get a random quote
```bash
quotegen
```

### Filter by category
```bash
quotegen --category motivation
quotegen -c wisdom
```

### Filter by author
```bash
quotegen --author Einstein
quotegen -a "Steve Jobs"
```

### List available categories
```bash
quotegen --list-categories
```

### List available authors
```bash
quotegen --list-authors
```

### Save quote to favorites
```bash
quotegen --save
quotegen -s
```

### Copy quote to clipboard
```bash
quotegen --copy
```

### Combine options
```bash
quotegen -c motivation --save --copy
```

### View saved favorites
```bash
quotegen fav
```

### Add your own quote
```bash
quotegen add "Your custom quote here" "Author Name"
quotegen add "Stay hungry, stay foolish" "Steve Jobs" -c motivation
```

## Bible Verses

Get random Bible verses with optional filtering.

```bash
# Random verse
quotegen bible

# Filter by book
quotegen bible --book Psalms
quotegen bible -b John

# Filter by topic
quotegen bible --topic faith
quotegen bible -t love

# Combine filters
quotegen bible -b Psalms -t trust --save --copy

# List available books
quotegen bible --list-books

# List available topics
quotegen bible --list-topics
```

## Quran Verses

Get random Quran verses with optional filtering.

```bash
# Random verse
quotegen quran

# Filter by surah
quotegen quran --surah Al-Baqarah
quotegen quran -s "Ash-Sharh"

# Filter by topic
quotegen quran --topic patience
quotegen quran -t faith

# Combine filters
quotegen quran -s Al-Baqarah -t patience --save --copy

# List available surahs
quotegen quran --list-surahs

# List available topics
quotegen quran --list-topics
```

## Categories

Built-in categories include:
- motivation
- wisdom
- life
- leadership
- courage

## User Data

User data is stored in `~/.quotegen/`:
- `favorites.json` - Your saved favorite quotes
- `user_quotes.json` - Your custom added quotes

## Requirements

- Python 3.8+
- Rich
- pyperclip

## License

MIT License