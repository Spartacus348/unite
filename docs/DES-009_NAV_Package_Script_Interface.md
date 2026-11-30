<a id="section-des-009-nav-package-script-interface">
</a>

# DES-009 NAV Package Script Interface

This document defines the interface for searching and extracting entries from navigation packages.

<a id="section-design-status">
</a>

## Design Status

Implemented: the [TMP-NAV-2 template's `search.sh`](templates/TMP-NAV-2/search.sh) implements the interface, and its behavior matches the [usage examples](#section-usage-examples). No NAV package has yet adopted it.

<a id="section-nav-package-script-inventory">
</a>

### NAV Package Script Inventory

No NAV packages currently have a search script. The [TMP-NAV-2 template](templates/TMP-NAV-2/doc.md) implements this interface as a starting point for packages. As packages gain scripts, this inventory lists them with their implementation status so changes to this design can be tracked across packages. How script updates are propagated remains to be determined.

<a id="section-purpose">
</a>

## Purpose

The package script helps people and other programs find and retrieve complete entries without reading an entire large navigation file. It provides an alternative to manually scanning the data, not necessarily a general-purpose database.

<a id="section-requirements">
</a>

## Requirements

This design applies to the search script included in each NAV package and to the people and programs that call it. It does not define the package layout, entry fields, or topic-specific schemas, which [DES-006](DES-006_Navigation_Document_Design.md#section-package-format) and each package define.

1. Users must be able to retrieve the package's entry schema.
2. Users must be able to search by term and retrieve an entry by exact `id`.
3. Users must be able to search entries by field and combine filters using AND and OR, including nested groups.
4. Users must be able to supply filters through arguments or saved JSON files. When both are supplied, users must explicitly specify whether to combine them with AND or OR; omitting this choice must produce an error.
5. Users must be able to order matching entries.
6. Entry results must be pipeable to other tools as a top-level JSON array of complete entries, including their identifiers.

<a id="section-design">
</a>

## Design

<a id="section-data-and-result-formats">
</a>

### Data and Result Formats

Package data remains in `entries.jsonl`, with a single complete entry object per line. Entry results are returned as a top-level JSON array rather than JSON Lines; tools that require JSON Lines can convert the array with `jq -c '.[]'`. Schema retrieval returns the schema itself.

Searchable fields must be declared directly under `properties` with a scalar `type`, or `type: array` and a scalar `items.type`. Schema compositions and references can be used for validation but not to determine searchable field types. Nested objects and nested arrays are not searchable or sortable. Field names `and` and `or` are reserved for filter groups.

<a id="section-command-interface">
</a>

### Command Interface

The script is invoked as `bash /path/to/package/search.sh [options]` from any working directory. With no options, all valid entries are returned. The script requires Bash, Python 3, and the Python `jsonschema` package with draft 2020-12 support. `--help` describes the options. Data and schema paths are resolved relative to the script; filter file paths are relative to the caller's working directory.

| Option | Behavior |
| --- | --- |
| `--schema` | Return the schema instead of searching; cannot be combined with search options. |
| `--term TEXT` | Search all directly declared string fields and string-array fields using case-insensitive substring matching, including substrings within array elements. |
| `--id ID` | Match the complete identifier case-sensitively. |
| `--filter JSON` | Add a JSON filter; repeatable. |
| `--filter-file PATH` | Add a filter from a JSON file; repeatable. |
| `--combine and\|or` | Combine the argument-filter group and file-filter group; required when both groups are supplied and invalid otherwise. |
| `--order FIELD[:asc\|desc]` | Sort by a field, defaulting to ascending; repeat for additional tie-breakers. |
| `--no-validate` | Disable entry schema, trimming, null, and identifier-uniqueness validation. |
| `--fail-fast` | Stop at the first entry error. |
| `--no-results-on-error` | Emit no result array when an entry error occurs. |

Repeated filters within each source group are combined with AND. The term, identifier, and combined filter result are combined with AND. All conditions are evaluated even if another condition has already failed, so encountered type errors are reported.

<a id="section-filter-format">
</a>

### Filter Format

Filters supplied as arguments and in saved files use the same JSON structure. Each filter is a nonempty JSON object. Its field conditions are combined with AND. A field condition is either a scalar equality value or an object containing exactly 1 operator: `eq`, `contains`, `lt`, `lte`, `gt`, `gte`, `empty`, or `nonempty`. The last 2 require the literal value `true`. A group is `{"and": [FILTER, ...]}` or `{"or": [FILTER, ...]}` with a nonempty array; groups and field conditions may be mixed in a single object and nested. Saved JSON filters cannot contain comments.

Equality supports both a scalar shorthand such as `{"category": "security"}` and an explicit form such as `{"category": {"eq": "security"}}`. Text equality and containment are case-insensitive by default; lookup by exact `id` remains exact. On a string field, containment tests for a substring. On an array, equality and text containment match a whole element, not a substring: `security` matches `Security` but not `cybersecurity`. A numeric comparison on an array matches if any element satisfies it. Comparisons involving nested arrays and objects remain unspecified.

Filters are type-strict: equality requires a value matching the field type or array element type; numeric comparisons require a numeric field or numeric array elements and a JSON number as the filter value; text containment requires a text field or text array elements and a text filter value. Incompatible types and `null` filter values are errors; values are not automatically converted. Referencing a field not defined by the schema is an error.

An absent optional field does not match ordinary conditions. Empty and non-empty tests are exceptions: empty matches an absent field, `""`, or `[]`; non-empty is its opposite. Thus `0`, `false`, and whitespace-only strings are non-empty. Entry `null` values are invalid, but with validation disabled they are treated as absent, including for empty tests; null array elements are ignored when evaluating a field, without changing the returned entry.

Numbers written with a fraction or exponent that overflow Python's floating-point range are rejected.

<a id="section-ordering">
</a>

### Ordering

Users can order results by multiple fields, with each successive field breaking ties and its direction chosen independently. Text ordering is case-insensitive, with uppercase before lowercase when values differ only by case in ascending order; descending order reverses that tie-breaker. Missing values sort last in either direction, as do `null` values encountered with validation disabled. Sorting by an array-valued field is an error. When all specified sort fields tie, entries retain their original file order.

Text matching and ordering use Unicode case folding. When folded strings tie in ordering, case is compared character by character (uppercase, lowercase, then uncased); original text breaks any remaining tie.

<a id="section-entry-validation-and-errors">
</a>

### Entry Validation and Errors

The package schema must disallow `null` entry values. By default, entry strings, including string elements in arrays, must have no leading or trailing whitespace; packages may relax this in their schemas and document exceptions in `doc.md`. Validation rejects untrimmed values rather than silently changing them. Empty strings are allowed unless the package schema imposes further restrictions.

The script additionally enforces the no-null and trimming rules recursively when validation is enabled. To permit whitespace for a particular string, its directly applicable property or array-item schema sets the extension `"x-allow-untrimmed": true`; packages must also remove any conflicting schema constraints and document the exception. The template schema rejects undeclared fields; packages extend its `properties` to add fields and must constrain their schemas to reject nulls. Duplicate identifiers are entry errors when validation is enabled; the first valid occurrence is retained.

Searches validate entries against the schema by default; an explicit argument disables validation. By default, validation reports all invalid entries, excludes them from results, and continues. With validation disabled, encountered values of the wrong type are errors rather than silently skipped. Malformed JSON lines follow the same error policy. An option short-circuits processing at the first entry error. Each entry error reports its `entries.jsonl` line number and a description on standard error.

By default, matching entries without errors are returned even when other entries have errors, and the script exits nonzero. A no-results-on-error option suppresses all entry results if any such errors occur. Short-circuiting may leave results incomplete. Without errors, no matches return `[]` and exit successfully; a single match is returned as a one-element array. Schema retrieval returns the schema itself, not an array.

Exit status `0` means success, `1` means at least 1 entry error, and `2` means an invocation, schema, dependency, or file error. Diagnostics go to standard error. Callers that cannot accept partial results check the script's status before consuming results; a pipeline alone may not expose that status.

<a id="section-usage-examples">
</a>

### Usage Examples

The following examples assume the current directory is a package containing `search.sh`. The template itself declares only `id` and has no entries. For the other fields below, assume a package schema declares `title` and `category` as strings, `score` as a number, and `tags` as an array of strings, and its `entries.jsonl` contains:

```jsonl
{"id":"NAV-1","title":"Security Guide","category":"security","score":8,"tags":["urgent","review"]}
{"id":"NAV-2","title":"Network Guide","category":"network","score":5,"tags":["security"]}
{"id":"NAV-3","title":"Security Checklist","category":"security","score":3,"tags":[]}
```

Retrieve the schema, all entries, or a single exact identifier:

```bash
bash search.sh --schema
bash search.sh
bash search.sh --id NAV-1
```

The last command returns a JSON array containing the complete `NAV-1` entry; `--id nav-1` returns `[]`. For a case-insensitive substring search across text fields and text-array elements, `bash search.sh --term security` matches all 3 entries.

Combine a field condition with a nested group:

```bash
bash search.sh \
  --filter '{"category":"security","or":[{"score":{"gte":5}},{"tags":{"contains":"urgent"}}]}'
```

This returns only `NAV-1`: its category is `security` and at least 1 condition in the `or` group matches. `--filter '{"tags":{"empty":true}}'` instead matches `NAV-3`. For array fields, `contains` matches a whole element: `"security"` matches `NAV-2`'s tags, but `"secur"` does not.

Sort the security entries by descending score, using ascending ID to break score ties:

```bash
bash search.sh --filter '{"category":"security"}' --order score:desc --order id:asc
```

The result contains `NAV-1` followed by `NAV-3`.

To reuse a filter, save the following as `security.json` in the caller's working directory:

```json
{"category":"security"}
```

```bash
bash search.sh --filter-file security.json --filter '{"score":{"gte":5}}' --combine or
```

This returns `NAV-1`, `NAV-2`, and `NAV-3`: either the saved category filter or the argument's score filter matches. With `--combine and`, both filters must match, and only `NAV-1` is returned. Repeated filters from the same source are ANDed before the 2 source groups are combined.

For downstream processing, the following example suppresses partial results and checks the status before using the output. It requires `jq`:

```bash
if results=$(bash search.sh --term security --no-results-on-error); then
  printf '%s\n' "$results" | jq -c '.[]'
else
  printf '%s\n' 'Search failed; no results consumed' >&2
fi
```

<a id="section-saved-filter-format-rationale">
</a>

### Saved Filter Format Rationale

Saved filters use JSON, which naturally represents nested AND and OR groups and is widely supported. JSON does not support comments.

Alternatives considered:

| Format | Considerations |
| --- | --- |
| YAML | Readable and supports comments, but has more complex parsing rules and may require another dependency. |
| TOML | Supports comments and structured data, but deeply nested groups can be awkward. |
| JSON5 | Allows comments and less punctuation than JSON, but requires a nonstandard JSON parser. |
| Query language | Expressions such as `(A OR B) AND C` can be compact and familiar, but require a parser and defined matching rules; full SQL would be considerably more ambitious. |

<a id="section-design-analysis">
</a>

## Design Analysis

Search is restricted to [directly declared scalar fields and scalar arrays](#section-data-and-result-formats), even when validation accepts more expressive schemas. This limits packages that use schema references, composition, or nested data; a future revision may need a way to resolve and query those structures.

When validation is disabled, [treating `null` as absent](#section-filter-format) prevents searches from distinguishing an explicitly null value from a missing field. This limits existence and data-quality checks on unvalidated entries.

[Partial results](#section-entry-validation-and-errors) can be consumed before a caller notices the nonzero exit status, particularly in a pipeline. The opt-in suppression of results mitigates this risk but does not protect callers that omit it; the default error policy may need reconsideration.

No NAV packages have adopted the interface, so its usability and performance on real package data remain untested. How changes to the interface and template scripts propagate to existing packages is also unresolved.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-006 Navigation Document Design](DES-006_Navigation_Document_Design.md) | Defines the NAV package format and its search and extraction expectations. |