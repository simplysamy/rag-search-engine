#!/usr/bin/env python3

import argparse, json, re

from lib.text_processing import process_text, stem
from lib.keyword_search import search

MAX_RESULTS = 5

def load_movies(path: str = "data/movies.json") -> list[dict]:
    with open(path) as f:
        data = json.load(f)
    return data["movies"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            
             # print the search query here
            print(f"Searching for: {args.query}")
            
            movies = load_movies()
            results = search(movies, args.query)
            for i, movie in enumerate(results, 1):
                print(f"{i}. {movie['title']}")
        case _:
            parser.print_help()

if __name__ == "__main__":
    main()
