"""Main entry point for the Movie Plot Twist Analyzer."""

from dotenv import load_dotenv

from .fetcher import MovieFetcher
from .analyzer import PlotTwistAnalyzer
from .categories import TWIST_CATEGORIES


def main():
    """Run the plot twist analysis pipeline."""
    load_dotenv()
    
    print("Movie Plot Twist Analyzer")
    print("=" * 40)
    
    # Initialize components
    fetcher = MovieFetcher()
    analyzer = PlotTwistAnalyzer()
    
    # Fetch 2025 movie data
    print("\nFetching 2025 movie data...")
    movies = fetcher.fetch_movies(year=2025)
    print(f"Found {len(movies)} movies")
    
    # Analyze plot twists
    print("\nAnalyzing plot twists...")
    results = analyzer.analyze_movies(movies)
    
    # Display results
    print("\nCommon Plot Twist Categories:")
    print("-" * 40)
    for category, count in results.get_category_counts().items():
        print(f"  {category}: {count}")
    
    print("\nAnalysis complete!")
    return results


if __name__ == "__main__":
    main()
