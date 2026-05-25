from .text_processing import process_text
 
MAX_RESULTS = 5
 
 
def search(movies: list[dict], query_str: str) -> list[dict]:
    """Search movies by checking if any processed query token
    appears in the processed title tokens."""
    query_tokens = process_text(query_str)
    results = []
    for movie in movies:
        title_tokens = process_text(movie["title"])
        if any(qt in title_tokens for qt in query_tokens):
            results.append(movie)
        if len(results) >= MAX_RESULTS:
            break
    return results