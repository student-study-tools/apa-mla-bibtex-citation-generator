#!/usr/bin/env python3
"""Format a web source into APA 7, MLA 9, Chicago, IEEE, and BibTeX from CLI arguments."""

import argparse
import re


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate academic citations in APA 7, MLA 9, Chicago, IEEE & BibTeX.")
    parser.add_argument("--author", required=True)
    parser.add_argument("--year", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--site", required=True)
    parser.add_argument("--url", required=True)
    parser.add_argument("--style", choices=["apa7", "mla9", "chicago", "ieee", "bibtex", "all"], default="all")
    args = parser.parse_args()

    key = re.sub(r"[^a-z0-9]+", "", args.author.lower())[:12] + args.year
    outputs = {
        "apa7": f"{args.author}. ({args.year}). {args.title}. {args.site}. {args.url}",
        "mla9": f'{args.author}. "{args.title}." {args.site}, {args.year}, {args.url}.',
        "chicago": f'{args.author}. "{args.title}." {args.site}. {args.year}. {args.url}.',
        "ieee": f'[1] {args.author}, "{args.title}," {args.site}, {args.year}. [Online]. Available: {args.url}',
        "bibtex": f"@misc{{{key},\n  author = {{{args.author}}},\n  title = {{{args.title}}},\n  howpublished = {{{args.site}}},\n  year = {{{args.year}}},\n  url = {{{args.url}}}\n}}",
    }
    if args.style == "all":
        for name, val in outputs.items():
            print(f"=== {name.upper()} ===\n{val}\n")
    else:
        print(outputs[args.style])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
