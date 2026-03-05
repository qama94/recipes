#!/usr/bin/env python3
"""Overlap analysis for recipe ingredients.

Parses recipe markdown files and identifies shared ingredients across recipes.
"""

import os
import re
import sys
from collections import defaultdict


def parse_ingredients(filepath):
    """Extract ingredients from a recipe markdown file.

    Expects a '## Ingredients' section followed by lines starting with '- '.

    Returns:
        list of str: Ingredient names in lowercase, or empty list if none found.
    """
    ingredients = []
    in_ingredients = False
    with open(filepath, "r") as f:
        for line in f:
            stripped = line.strip()
            if re.match(r"^##\s+Ingredients", stripped, re.IGNORECASE):
                in_ingredients = True
                continue
            if in_ingredients:
                if stripped.startswith("## "):
                    break
                match = re.match(r"^-\s+(.+)", stripped)
                if match:
                    ingredients.append(match.group(1).strip().lower())
    return ingredients


def find_recipe_files(directory):
    """Find all markdown recipe files in the given directory."""
    recipes = {}
    for filename in sorted(os.listdir(directory)):
        if filename.endswith(".md") and filename != "README.md":
            filepath = os.path.join(directory, filename)
            name = os.path.splitext(filename)[0].replace("_", " ").replace("-", " ").title()
            ingredients = parse_ingredients(filepath)
            if ingredients:
                recipes[name] = ingredients
    return recipes


def compute_overlap(recipes):
    """Compute pairwise ingredient overlap between recipes."""
    names = sorted(recipes.keys())
    overlaps = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a_set = set(recipes[names[i]])
            b_set = set(recipes[names[j]])
            shared = sorted(a_set & b_set)
            if shared:
                overlaps.append((names[i], names[j], shared))
    return overlaps


def ingredient_frequency(recipes):
    """Count how many recipes each ingredient appears in.

    Returns:
        dict: Mapping of ingredient names to lists of recipe names.
    """
    freq = defaultdict(list)
    for name, ingredients in recipes.items():
        for ing in ingredients:
            freq[ing].append(name)
    return freq


def main():
    directory = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

    recipes = find_recipe_files(directory)

    if not recipes:
        print("No recipe files with ingredients found.")
        sys.exit(1)

    print("=" * 50)
    print("Recipe Overlap Analysis")
    print("=" * 50)

    # List recipes and their ingredients
    print(f"\nFound {len(recipes)} recipe(s):\n")
    for name, ingredients in sorted(recipes.items()):
        print(f"  {name}: {', '.join(ingredients)}")

    # Pairwise overlap
    overlaps = compute_overlap(recipes)
    print("\n" + "-" * 50)
    print("Pairwise Ingredient Overlap")
    print("-" * 50)
    if overlaps:
        for a, b, shared in overlaps:
            pct_a = len(shared) / len(recipes[a]) * 100 if recipes[a] else 0
            pct_b = len(shared) / len(recipes[b]) * 100 if recipes[b] else 0
            print(f"\n  {a} & {b}: {len(shared)} shared ingredient(s)")
            print(f"    Shared: {', '.join(shared)}")
            print(f"    {pct_a:.0f}% of {a}, {pct_b:.0f}% of {b}")
    else:
        print("\n  No overlapping ingredients found.")

    # Ingredient frequency
    freq = ingredient_frequency(recipes)
    multi = {k: v for k, v in freq.items() if len(v) > 1}
    print("\n" + "-" * 50)
    print("Most Common Ingredients (across multiple recipes)")
    print("-" * 50)
    if multi:
        for ing, names in sorted(multi.items(), key=lambda x: -len(x[1])):
            print(f"  {ing}: appears in {len(names)} recipe(s) ({', '.join(sorted(names))})")
    else:
        print("\n  No ingredients appear in more than one recipe.")

    print()


if __name__ == "__main__":
    main()
