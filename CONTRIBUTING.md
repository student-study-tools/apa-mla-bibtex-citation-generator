# Contributing to apa-mla-bibtex-citation-generator

Pull requests and issue reports that add missing entries or fix outdated details are welcome.

1. Keep `data/*.csv` column headers intact.
2. Keep `tools/` scripts standard-library Python 3.9+ only.
3. Verify locally before opening a PR:

```bash
python3 tools/cite_formatter.py --author "OpenAI" --year 2026 --title "Prompt Guide" --site "OpenAI Docs" --url "https://platform.openai.com/docs" --style all
```