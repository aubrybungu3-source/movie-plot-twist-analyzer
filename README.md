# Movie Plot Twist Analyzer

An application that extracts and identifies common plot twists in 2025 movies using natural language processing and pattern recognition.

## Features

- Fetch movie plot summaries from various sources
- Analyze narrative structures to identify plot twists
- Categorize plot twists by type (e.g., identity reveal, time manipulation, betrayal)
- Generate statistics on common plot twist patterns
- Export analysis results in multiple formats

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m src.main
```

## Project Structure

```
movie-plot-twist-analyzer/
├── src/
│   ├── __init__.py
│   ├── main.py           # Entry point
│   ├── fetcher.py        # Movie data fetching
│   ├── analyzer.py       # Plot twist analysis
│   └── categories.py     # Plot twist categorization
├── requirements.txt
└── README.md
```

## License

MIT
