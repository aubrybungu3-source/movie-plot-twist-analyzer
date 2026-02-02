"""Module for analyzing plot twists in movie summaries."""

from dataclasses import dataclass, field
from collections import Counter
import os

from openai import OpenAI

from .fetcher import Movie
from .categories import TWIST_CATEGORIES, categorize_twist


@dataclass
class PlotTwist:
    """Represents an identified plot twist."""
    
    description: str
    category: str
    confidence: float
    movie_title: str


@dataclass
class AnalysisResults:
    """Container for analysis results."""
    
    twists: list[PlotTwist] = field(default_factory=list)
    movies_analyzed: int = 0
    
    def add_twist(self, twist: PlotTwist):
        """Add a twist to the results."""
        self.twists.append(twist)
    
    def get_category_counts(self) -> dict[str, int]:
        """Get counts of twists by category."""
        counter = Counter(twist.category for twist in self.twists)
        return dict(counter.most_common())
    
    def get_twists_by_category(self, category: str) -> list[PlotTwist]:
        """Get all twists in a specific category."""
        return [t for t in self.twists if t.category == category]


class PlotTwistAnalyzer:
    """Analyzes movie plots to identify and categorize plot twists."""
    
    def __init__(self):
        """Initialize the analyzer."""
        self.client = None
        if os.getenv("OPENAI_API_KEY"):
            self.client = OpenAI()
    
    def analyze_movies(self, movies: list[Movie]) -> AnalysisResults:
        """
        Analyze a list of movies for plot twists.
        
        Args:
            movies: List of movies to analyze
            
        Returns:
            AnalysisResults containing all identified twists
        """
        results = AnalysisResults()
        
        for movie in movies:
            twists = self._analyze_single_movie(movie)
            for twist in twists:
                results.add_twist(twist)
        
        results.movies_analyzed = len(movies)
        return results
    
    def _analyze_single_movie(self, movie: Movie) -> list[PlotTwist]:
        """Analyze a single movie for plot twists."""
        if self.client:
            return self._analyze_with_llm(movie)
        return self._analyze_with_rules(movie)
    
    def _analyze_with_llm(self, movie: Movie) -> list[PlotTwist]:
        """Use LLM to identify plot twists."""
        prompt = f"""Analyze the following movie plot and identify any plot twists.
        
Movie: {movie.title} ({movie.year})
Plot: {movie.plot_summary}

For each plot twist found, provide:
1. A brief description
2. The category (one of: {', '.join(TWIST_CATEGORIES.keys())})
3. Confidence score (0-1)

Return as JSON array."""

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        
        # TODO: Parse response and create PlotTwist objects
        return []
    
    def _analyze_with_rules(self, movie: Movie) -> list[PlotTwist]:
        """Use rule-based analysis to identify plot twists."""
        twists = []
        plot_lower = movie.plot_summary.lower()
        
        # Check for common twist patterns
        twist_patterns = {
            "identity_reveal": ["was actually", "turns out to be", "revealed to be", "was the villain"],
            "time_manipulation": ["time loop", "went back in time", "future self", "past self"],
            "betrayal": ["betrays", "double cross", "secret agenda", "working for"],
            "death_fake": ["faked death", "wasn't really dead", "comes back", "still alive"],
            "reality_twist": ["was a dream", "simulation", "in their mind", "not real"],
        }
        
        for category, patterns in twist_patterns.items():
            for pattern in patterns:
                if pattern in plot_lower:
                    twists.append(PlotTwist(
                        description=f"Detected '{pattern}' pattern",
                        category=category,
                        confidence=0.7,
                        movie_title=movie.title
                    ))
                    break
        
        return twists
