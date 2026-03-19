import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def clean_and_validate_venue_data(raw_data):
    """
    Validates input data such as ratings, number of visitors, and reviews.
    Applies constraints:
      - Ratings between 1 and 5
      - Visitors >= 0
      - Reviews should be a list of strings
      
    If data is missing or invalid, default values are provided to ensure
    the pipeline does not crash, and invalid entries are logged.
    
    Returns a cleaned dictionary of venue data.
    """
    cleaned_data = {
        "is_valid": True,
        "rating": None,
        "visitors": 0,
        "review_count": 0,
        "reviews": []
    }
    
    # Validate Rating
    try:
        rating = float(raw_data.get('rating', 0))
        if 1.0 <= rating <= 5.0:
            cleaned_data['rating'] = rating
        else:
            logger.warning(f"Invalid rating {rating} for venue. Must be between 1 and 5.")
            cleaned_data['rating'] = 3.0  # Default neutral rating
    except (ValueError, TypeError):
        logger.warning(f"Invalid rating format for venue: {raw_data.get('rating')}. Setting to neutral 3.0.")
        cleaned_data['rating'] = 3.0

    # Validate Visitors
    try:
        visitors = int(raw_data.get('visitors', 0))
        if visitors >= 0:
            cleaned_data['visitors'] = visitors
        else:
            logger.warning(f"Negative visitor count {visitors} is not allowed. Resetting to 0.")
            cleaned_data['visitors'] = 0
    except (ValueError, TypeError):
        logger.warning(f"Invalid visitor count format: {raw_data.get('visitors')}. Resetting to 0.")
        cleaned_data['visitors'] = 0

    # Validate Reviews
    reviews = raw_data.get('reviews', [])
    if isinstance(reviews, list):
        cleaned_reviews = [str(r) for r in reviews if str(r).strip()]
        cleaned_data['reviews'] = cleaned_reviews
        cleaned_data['review_count'] = len(cleaned_reviews)
    else:
        logger.warning(f"Invalid reviews format for venue. Expected a list.")
        cleaned_data['reviews'] = []
        cleaned_data['review_count'] = 0
        
    logger.info(f"Validated Data: Rating={cleaned_data['rating']}, Visitors={cleaned_data['visitors']}, Reviews={cleaned_data['review_count']}")

    return cleaned_data
