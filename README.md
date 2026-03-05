# Recipes

A collection of recipes with an ingredient overlap analysis tool.

## Recipes

- [Guacamole](guacamole.md)
- [Salsa](salsa.md)
- [Hummus](hummus.md)

## Overlap Analysis

Use the overlap analysis script to find shared ingredients across recipes:

```bash
python3 overlap_analysis.py
```

You can also point it at a different directory of recipe files:

```bash
python3 overlap_analysis.py /path/to/recipes
```

### Adding New Recipes

Create a markdown file with this structure:

```markdown
# Recipe Name

## Ingredients

- ingredient one
- ingredient two

## Instructions

1. Step one.
2. Step two.
```

The overlap analysis script will automatically pick up any `.md` file (except `README.md`) in the directory.
