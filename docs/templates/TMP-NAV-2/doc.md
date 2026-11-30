<a id="section-tmp-nav-2">
</a>

# TMP-NAV-2

This navigation package contains [entries](entries.jsonl), an entry [schema](schema.json), and a [search script](search.sh).

<a id="section-purpose">
</a>

## Purpose

<a id="section-search-usage">
</a>

## Search Usage

Requires Bash, Python 3, and the Python `jsonschema` package with draft 2020-12 support. Run `bash /path/to/TMP-NAV-2/search.sh --help` from any directory. With no options the script returns all valid entries as a JSON array; `--schema` returns the schema, `--term TEXT` searches declared text fields case-insensitively, and `--id ID` retrieves an exact, case-sensitive identifier. The template currently declares only `id`; packages must document their additional searchable fields and any whitespace exceptions.

Use `--filter JSON` or `--filter-file PATH` for field filters, and `--order FIELD[:asc|desc]` for ordering. For example, `bash search.sh --filter '{"id":{"contains":"nav"}}' --order id:asc`. Both filter sources require `--combine and` or `--combine or`. The complete [grammar](../../DES-009_NAV_Package_Script_Interface.md#section-filter-format), [validation rules](../../DES-009_NAV_Package_Script_Interface.md#section-entry-validation-and-errors), and [error options](../../DES-009_NAV_Package_Script_Interface.md#section-command-interface) are in [DES-009](../../DES-009_NAV_Package_Script_Interface.md).

Entry errors are reported with line numbers on standard error; valid partial results are returned unless `--no-results-on-error` is set. Exit status `0` indicates success, `1` indicates entry errors, and `2` indicates an invocation, schema, dependency, or file error. Check the script's status when piping its output.

<a id="section-key">
</a>

## Key

1a.
1b.

<a id="section-companion-documents">
</a>

## Companion Documents
| Document | Description |
| --- | --- |