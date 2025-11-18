#!/usr/bin/env python3

import argparse

from check_json import python_data
from search_title import ranking_movies

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            query = args.query
            data = python_data()['movies']
            movies = ranking_movies(data, query.lower())
            for movie in movies:
                print(movie[0])

        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
