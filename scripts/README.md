# Documentation Check Scripts

`check_docs.py` runs repeatable, read-only checks on selected Markdown files. It uses only Python's standard library.

## Usage

Run the default check from any working directory:

```sh
python3 /path/to/project/scripts/check_docs.py
```

With no paths, the script checks Markdown files under the project's `docs/` directory. Pass one or more files or directories to check a narrower or broader selection:

```sh
python3 scripts/check_docs.py docs/DES-003_Language_Standards.md
python3 scripts/check_docs.py docs ref
```

The script checks trailing whitespace, local Markdown inline links and HTML `href` targets, supported heading and HTML ID fragments, and same-file Markdown footnote references. External links are skipped. Fenced code blocks do not contribute links, footnotes, or anchors.

## Results

- Exit code `0`: all selected checks passed.
- Exit code `1`: one or more document issues were found.
- Exit code `2`: an input path is missing or invalid, or no Markdown files were selected.

## Supported Syntax and Limits

- Link checking covers inline Markdown links and images, plus HTML `href` attributes. Reference-style Markdown links are not checked.
- Heading fragments use a GitHub-like slug for ATX and Setext headings, including duplicate-heading suffixes. Explicit HTML `id` and `<a name>` anchors are also recognized.
- Markdown renderers differ in heading slug rules. This checker supports common cases; verify unusual or renderer-specific fragments in the target renderer.
- Fragments on non-Markdown/HTML targets are reported as unverifiable. Local paths are resolved relative to the document containing the link.
- Footnote definitions and references are checked within the same file. The checker does not assess prose quality, link usefulness, external URL availability, or all Markdown syntax.

Run the unit tests with:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py'
```