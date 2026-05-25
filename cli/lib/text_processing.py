import re, string

STOP_WORDS = {
    "the", "a", "an", "is", "in", "of", "and", "to", "it",
    "for", "on", "with", "at", "by", "from", "as", "or",
    "was", "were", "be", "been", "being", "have", "has",
    "had", "do", "does", "did", "but", "not", "this", "that",
    "these", "those", "then", "so", "if", "no", "nor", "too",
}


def stem(word: str) -> str:
    """Simple rule-based stemmer: strips common suffixes."""
    if word.endswith("ing") and len(word) > 4:
        return word[:-3]
    if word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def process_text(text: str) -> list[str]:
    """Full text processing pipeline:
    1. Case insensitivity  — convert to lowercase
    2. Remove punctuation  — keep only letters, digits, spaces
    3. Tokenization         — split into individual words
    4. Stop word removal    — drop common words that add no meaning
    5. Stemming             — reduce words to their stems
    """
    text = text.lower()                        # 1. lowercase
    text = re.sub(r"[^a-z0-9\s]", "", text)    # 2. remove punctuation
    tokens = text.split()                      # 3. tokenize
    tokens = [t for t in tokens if t not in STOP_WORDS]  # 4. stop words
    tokens = [stem(t) for t in tokens]         # 5. stem
    return tokens


 
 
def remove_punctuation(text: str) -> str:
    """Remove all punctuation from text using str.translate().
 
    Examples:
        "Boots the bear!" -> "Boots the bear"
        "The wonderful bear, Boots" -> "The wonderful bear Boots"
    """
    return text.translate(str.maketrans("", "", string.punctuation))