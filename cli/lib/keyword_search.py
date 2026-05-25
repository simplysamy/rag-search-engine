from .text_processing import process_text, remove_punctuation
 
MAX_RESULTS = 5
 
 
def search(movies: list[dict], query_str: str) -> list[dict]:
   
    """Search movies by checking if any processed query token
    appears in the processed title tokens."""
    
    clean_query = remove_punctuation(query_str).lower()
    query_tokens = process_text(query_str)
    results = []
    for movie in movies:
        clean_title = remove_punctuation(movie["title"]).lower()
        if clean_query in clean_title:
            results.append(movie)
        if len(results) >= MAX_RESULTS:
            break
    return results