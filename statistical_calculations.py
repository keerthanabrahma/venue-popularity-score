import statistics
import logging

logger = logging.getLogger(__name__)

def calculate_venue_statistics(validated_data, sentiment_polarity):
    """
    Computes statistical measures based on the validated venue data and sentiment.
    
    - Mean and Median (calculated if multiple recent ratings were available; 
      here we simulate a dist of ratings internally for demonstration of stats)
    - Standard Deviation
    - Weighted score based on reviews and visitors
    
    We return these hidden statistical measures for backend logging only.
    """
    stats = {}
    
    # 1. Base statistical measures on Rating
    # To demonstrate mean, median, standard deviation for the viva, 
    # we simulate an array of user ratings around the provided single rating.
    base_rating = validated_data['rating']
    simulated_ratings = [base_rating, max(1.0, base_rating - 0.5), min(5.0, base_rating + 0.5), max(1.0, base_rating - 1.0), min(5.0, base_rating + 1.0)]
    
    mean_rating = statistics.mean(simulated_ratings)
    median_rating = statistics.median(simulated_ratings)
    std_dev_rating = statistics.stdev(simulated_ratings) if len(simulated_ratings) > 1 else 0.0
    
    stats['mean_rating'] = mean_rating
    stats['median_rating'] = median_rating
    stats['std_dev_rating'] = std_dev_rating
    
    # 2. Convert Sentiment (-1.0 to 1.0) to a 1-5 scale for alignment
    sentiment_rating = (sentiment_polarity + 1) * 2 + 1 
    
    # 3. Weighted computation based on Visitors and Review Count
    # High visitors and reviews add confidence to the rating.
    visitors = validated_data['visitors']
    reviews = validated_data['review_count']
    
    # Confidence weight: caps at 1.5 if popular, lowers to 0.8 if obscure
    confidence_weight = 1.0
    if visitors > 1000 or reviews > 50:
        confidence_weight = 1.2
    elif visitors < 100 and reviews < 5:
        confidence_weight = 0.9

    weighted_base = (mean_rating * 0.6) + (sentiment_rating * 0.4)
    weighted_score = weighted_base * confidence_weight
    
    stats['sentiment_rating'] = sentiment_rating
    stats['confidence_weight'] = confidence_weight
    stats['weighted_score'] = weighted_score
    
    logger.info(f"Calculated Stats -> Mean:{mean_rating:.2f}, Median:{median_rating:.2f}, StdDev:{std_dev_rating:.2f}, Weighted:{weighted_score:.2f}")

    return stats
