import logging

logger = logging.getLogger(__name__)

def compute_final_popularity_score(stats):
    """
    Normalizes the computed statistical measures to a 0-100 scale 
    Venue Popularity Score.
    """
    weighted_score = stats.get('weighted_score', 3.0)
    
    # The weighted score is fundamentally on a 1-5 scale, modified by confidence. 
    # Max possible is roughly 5 * 1.2 = 6. Min possible is 1 * 0.9 = 0.9.
    
    # Min-Max Normalization to 0-100
    # X_norm = (X - X_min) / (X_max - X_min) * 100
    # Standard 1-5 rating without confidence min max:
    X_min = 1.0
    X_max = 5.5 # Giving some headroom for high confidence scores
    
    normalized_score = ((weighted_score - X_min) / (X_max - X_min)) * 100
    
    # Cap between 0 and 100
    final_score = max(0, min(100, int(normalized_score)))
    
    logger.info(f"Computed final Popularity Score (Min-Max Normalized): {final_score}")
    
    return final_score
