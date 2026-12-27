# CLI reference, dataset schemas, and workflows

Technical documentation for `apa-mla-bibtex-citation-generator` (`tools/cite_formatter.py` and `data/`).

## Running `cite_formatter.py`

```bash
python3 tools/cite_formatter.py --author "OpenAI" --year 2026 --title "Prompt Guide" --site "OpenAI Docs" --url "https://platform.openai.com/docs" --style all
```

Options:
- `--author`: Positional or optional input argument
- `--year`: Positional or optional input argument
- `--title`: Positional or optional input argument
- `--site`: Positional or optional input argument
- `--url`: Positional or optional input argument
- `--style`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_source_style_matrix.csv` (60 rows): `source_type, citation_style, category, required_fields, pattern_template`
- `data/02_citation_styles.csv` (20 rows): `style_name, academic_field, format_snippet`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Citation Generator: APA, MLA, BibTeX](https://chromewebstore.google.com/detail/icmakikcahiegbdpgkcbafjblcgaenkb?utm_source=github&utm_medium=docs&utm_campaign=apa-mla-bibtex-citation-generator) from the Chrome Web Store.