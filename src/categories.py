"""Plot twist categories and classification helpers."""

# Common plot twist categories with descriptions
TWIST_CATEGORIES = {
    "identity_reveal": "Character's true identity is revealed (villain, hero, relative, etc.)",
    "time_manipulation": "Time travel, loops, or temporal paradoxes",
    "betrayal": "Trusted character betrays protagonist or switches sides",
    "death_fake": "Character's death was faked or they return from the dead",
    "reality_twist": "Events were a dream, simulation, or hallucination",
    "unreliable_narrator": "Narrator's account is revealed to be false or biased",
    "hidden_connection": "Characters discover unexpected relationship or connection",
    "role_reversal": "Protagonist and antagonist roles are swapped",
    "prophecy_subversion": "Prophecy is fulfilled in unexpected way",
    "secret_organization": "Hidden group controlling events is revealed",
    "memory_manipulation": "Character's memories are false or altered",
    "parallel_universe": "Events occur in alternate reality or multiverse",
}


def categorize_twist(description: str) -> str:
    """
    Categorize a plot twist based on its description.
    
    Args:
        description: Text description of the plot twist
        
    Returns:
        Category key from TWIST_CATEGORIES
    """
    description_lower = description.lower()
    
    # Keyword mapping to categories
    keyword_map = {
        "identity_reveal": ["identity", "actually was", "revealed to be", "villain all along"],
        "time_manipulation": ["time", "loop", "future", "past", "temporal"],
        "betrayal": ["betray", "traitor", "double agent", "switched sides"],
        "death_fake": ["fake death", "still alive", "returned", "not dead"],
        "reality_twist": ["dream", "simulation", "hallucination", "not real", "imagined"],
        "unreliable_narrator": ["narrator", "lying", "false story", "unreliable"],
        "hidden_connection": ["related", "siblings", "family", "connection"],
        "role_reversal": ["hero becomes", "villain becomes", "switch roles"],
        "prophecy_subversion": ["prophecy", "chosen one", "destiny"],
        "secret_organization": ["secret society", "illuminati", "shadow government"],
        "memory_manipulation": ["memory", "forgot", "implanted", "false memories"],
        "parallel_universe": ["multiverse", "parallel", "alternate reality"],
    }
    
    for category, keywords in keyword_map.items():
        for keyword in keywords:
            if keyword in description_lower:
                return category
    
    return "identity_reveal"  # Default category


def get_category_description(category: str) -> str:
    """Get the description for a category."""
    return TWIST_CATEGORIES.get(category, "Unknown category")
