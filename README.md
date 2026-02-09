# DietApp MVP

This is a lightweight CLI prototype that helps capture recipes from social sources (YouTube, Instagram, TikTok, etc.), generate a unified grocery list, and compare scanned items to planned macros.

## Features

- Capture recipes with a source URL and ingredient-level macros.
- Build a consolidated grocery list with itemized quantities.
- Summarize total macros across all planned recipes.
- Scan items in the grocery store and compare actual macros to the plan.

## Getting Started

```bash
python -m dietapp.app
```

## Example Workflow

1. Choose **Add recipe** and provide the recipe source URL.
2. Add ingredients with quantities, units, and macros per unit.
3. Choose **View grocery list** to see the combined items and total macros.
4. Choose **Scan item** to input macros for a product and compare with the target.

## Next Steps

- Add URL parsing to extract ingredients from recipe videos/posts.
- Persist barcode scans and add barcode lookup integrations.
- Build a mobile-friendly UI for in-store scanning.
