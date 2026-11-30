# DES-009 NAV Package Script Interface

This document will define the interface for searching and extracting entries from navigation packages.

## Design Status

Unimplemented.

### NAV Package Script Inventory

No NAV packages currently have a search script. The `TMP-NAV-2` template's `search.sh` is empty and is not a package implementation. As packages gain scripts, list them here and record their implementation status so changes to this design can be tracked across packages. How script updates are propagated remains to be determined.

### Design Analysis

The requirements and initial filtering, ordering, and error-handling semantics are defined; the detailed interface design has not yet been developed or implemented. Command syntax and the full JSON filter structure remain to be specified.

An absent field and a `null` value are distinct in the underlying entry: one was not supplied, while the other was explicitly set to `null`. This distinction could matter for future existence or data-quality checks. Entry `null` values are invalid, but when validation is disabled they are treated as absent for filtering and ordering without changing the returned entry.

Returning partial results is useful when some entries are invalid, but a downstream tool can consume them before the nonzero exit status is known. Callers must check the search command's status, or use the option that suppresses results on errors when partial results are unacceptable. A pipeline alone may not expose the search command's status.

## Purpose

The package script helps people and other programs find and retrieve complete entries without reading an entire large navigation file. It provides an alternative to manually scanning the data, not necessarily a general-purpose database.

## Requirements

1. Users must be able to retrieve the package's entry schema.
2. Users must be able to search by term and retrieve an entry by exact `id`.
3. Users must be able to search entries by field and combine filters using AND and OR, including nested groups.
4. Users must be able to supply filters through arguments or saved JSON files. When both are supplied, users must explicitly specify whether to combine them with AND or OR; omitting this choice must produce an error.
5. Users must be able to order matching entries.
6. Entry results must be pipeable to other tools as a top-level JSON array of complete entries, including their identifiers.

## Design

### Data and Result Formats

Package data remains in `entries.jsonl`, with one complete entry object per line. Entry results are returned as a top-level JSON array rather than JSON Lines; tools that require JSON Lines can convert the array with `jq -c '.[]'`. Schema retrieval returns the schema itself.

### Filtering and Ordering

The interface borrows the concepts of filtering and ordering from SQL without requiring a database or implementing SQL. Filters supplied as arguments and in saved files use the same JSON structure. Filters support nested AND and OR groups, equality, text containment, numeric comparisons (`<`, `>`, `<=`, and `>=`), and empty and non-empty tests. When both file and argument filters are supplied, the user must explicitly choose AND or OR to combine them; omission is an error.

Equality supports both a scalar shorthand such as `{"category": "security"}` and an explicit form such as `{"category": {"eq": "security"}}`. Text equality and containment are case-insensitive by default; lookup by exact `id` remains exact. On a string field, containment tests for a substring. On an array, equality and text containment match a whole element, not a substring: `security` matches `Security` but not `cybersecurity`. A numeric comparison on an array matches if any element satisfies it. Comparisons involving nested arrays and objects remain unspecified.

Filters are type-strict: equality requires a value matching the field type or array element type; numeric comparisons require a numeric field or numeric array elements and a JSON number as the filter value; text containment requires a text field or text array elements and a text filter value. Incompatible types and `null` filter values are errors; values are not automatically converted. Referencing a field not defined by the schema is an error.

An absent optional field does not match ordinary conditions. Empty and non-empty tests are exceptions: empty matches an absent field, `""`, or `[]`; non-empty is its opposite. Thus `0`, `false`, and whitespace-only strings are non-empty. Entry `null` values are invalid, but with validation disabled they are treated as absent, including for empty tests.

Users can order results by multiple fields, with each successive field breaking ties and its direction chosen independently. Text ordering is case-insensitive, with uppercase before lowercase when values differ only by case in ascending order; descending order reverses that tie-breaker. Missing values sort last in either direction, as do `null` values encountered with validation disabled. Sorting by an array-valued field is an error. When all specified sort fields tie, entries retain their original file order.

### Entry Validation and Errors

The package schema must disallow `null` entry values. By default, entry strings, including string elements in arrays, must have no leading or trailing whitespace; packages may relax this in their schemas and document exceptions in `doc.md`. Validation rejects untrimmed values rather than silently changing them. Empty strings are allowed unless the package schema imposes further restrictions.

Searches validate entries against the schema by default; an explicit argument disables validation. By default, validation reports all invalid entries, excludes them from results, and continues. With validation disabled, encountered values of the wrong type are errors rather than silently skipped. Malformed JSON lines follow the same error policy. An option short-circuits processing at the first entry error. Each entry error reports its `entries.jsonl` line number and a description on standard error.

By default, matching entries without errors are returned even when other entries have errors, and the script exits nonzero. A no-results-on-error option suppresses all entry results if any such errors occur. Short-circuiting may leave results incomplete. Without errors, no matches return `[]` and exit successfully; a single match is returned as a one-element array. Schema retrieval returns the schema itself, not an array.

### Saved Filter Format

Saved filters use JSON, which naturally represents nested AND and OR groups and is widely supported. JSON does not support comments.

Alternatives considered:

| Format | Considerations |
| --- | --- |
| YAML | Readable and supports comments, but has more complex parsing rules and may require another dependency. |
| TOML | Supports comments and structured data, but deeply nested groups can be awkward. |
| JSON5 | Allows comments and less punctuation than JSON, but requires a nonstandard JSON parser. |
| Query language | Expressions such as `(A OR B) AND C` can be compact and familiar, but require a parser and defined matching rules; full SQL would be considerably more ambitious. |

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-006 Navigation Document Design](DES-006_Navigation_Document_Design.md) | Defines the NAV package format and its search and extraction expectations. |