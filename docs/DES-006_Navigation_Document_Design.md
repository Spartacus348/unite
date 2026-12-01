<a id="section-des-006-navigation-document-design">
</a>

# DES-006 Navigation Document Design

This document defines navigation documents for contributors who write or review project documentation.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Table format | [TMP-NAV](templates/TMP-NAV-1.md) provides a table skeleton, and [NAV-001](NAV-001_Table_Of_Contents.md) uses tables for navigation. A 2026-11-30 review checked the NAV documents against this design and corrected the opening descriptions of [NAV-002](NAV-002_Glossary.md) and [NAV-003](NAV-003_Acronyms.md). |
| Table of contents layout | [NAV-001](NAV-001_Table_Of_Contents.md) has a table for each informative document type followed by a Retired Documents table. The same review added NAV-001's own entry and replaced descriptions that repeated document titles. |
| Package format | [TMP-NAV-2](templates/TMP-NAV-2/doc.md) provides a package skeleton; no NAV package has yet implemented the format. |
| Package entry point | The template links to the package files and includes Purpose, Search Usage, Key, and Companion Documents sections; the topic and search usage remain to be supplied. |
| Package data and schema | The template's `entries.jsonl` is empty, and its `schema.json` defines the common entry identifier; topic-specific fields remain to be supplied. |
| Search and extraction | The template's `search.sh` implements the interface in DES-009; no NAV package has yet adopted it. |

<a id="section-purpose">
</a>

## Purpose

Readers need to find information within a specific topic without knowing its exact location. Short collections need a readily browsable format, while large collections need both searchable data and a human-readable way to narrow down the choices.

<a id="section-requirements">
</a>

## Requirements

This design applies to project-authored navigation (NAV) documents. It covers lookup information and links, not the detailed content of the documents being indexed.

1. Readers must be able to identify the topic and purpose of a NAV document and find relevant entries and their destinations or definitions.
2. Navigation collections must be navigable by both people and computers across a wide range of collection sizes.
3. Navigation information must be maintainable as entries and destinations change.

<a id="section-design">
</a>

## Design

<a id="section-scope-and-format-selection">
</a>

### Scope and Format Selection

A NAV document provides lookups for a focused topic, such as a table of contents, glossary, or acronym list. Entries provide the information needed to identify the subject and either its definition or a link to its destination. Links can point to specific sections when that helps readers find the information.

The author selects the format according to whether readers can reasonably scan and navigate the collection. Relevant factors include the number and length of entries, the number of tables, and how easily readers can distinguish choices. There is no fixed size threshold. A growing collection changes to the package format when tables no longer support human navigation; a smaller collection can return to tables if they again provide practical navigation.

<a id="section-table-format">
</a>

### Table Format

The table format is a Markdown document with a title, an opening description, and a Purpose section. Its main body consists of 1 or more Markdown tables under descriptive headings. Columns suit the topic and identify each entry and its destination or definition. Tables may group entries by category or order them alphabetically when this improves lookup.

The document ends with the Companion Documents table described in [DES-001](DES-001_Documentation_Design.md#section-companion-documents-table), followed by an optional Sources section. [TMP-NAV](templates/TMP-NAV-1.md) provides a starting skeleton.

<a id="section-table-of-contents-layout">
</a>

### Table of Contents Layout

[NAV-001](NAV-001_Table_Of_Contents.md) is the project's table of contents and uses the table format. After its Purpose section, it has 1 table for each informative document type, each under a heading naming the type, in this order: Design, Reference, Developer Instructions, User Instructions, and Navigation. A Retired Documents table follows the type tables, and Companion Documents ends the document. A table with no entries keeps its heading and header row.

Each table has Document and Description columns. The Document column links to the document with link text giving its identifier and title, such as `DES-001 Documentation Design`; a NAV package entry links to its `doc.md` entry point. The Description column briefly states what the document covers. Entries are ordered by identifier. A retired entry links to the document in `retired/`, and its description also states why the document was retired. Templates are not listed; [DES-001](DES-001_Documentation_Design.md#section-companion-documents) links to them.

<a id="section-package-format">
</a>

### Package Format

A package groups the following files in a directory named `NAV-###_Descriptive_Name`, using the document's NAV identifier and descriptive name:

| File | Role |
| --- | --- |
| `doc.md` | Entry point describing the topic, purpose, package contents, search usage, and human navigation key. |
| `entries.jsonl` | Newline-delimited JavaScript Object Notation (JSON) data, with 1 complete entry object per line. |
| `schema.json` | JSON Schema defining 1 entry object and its fields. |
| `search.sh` | Bash script for searching entries and extracting an entry by identifier. |

The [TMP-NAV-2](templates/TMP-NAV-2/doc.md) package is a starting template for this format; its schema can be extended for a topic.

The Markdown entry point uses the common title, opening description, Purpose, and Companion Documents elements. It links to the other package files and any applicable Sources section follows Companion Documents. Indexes and companion links point to this entry point rather than only to the package directory.

Each entry has a nonempty string `id` that is unique within the package. An identifier remains stable when an entry's other fields change, and is not reused for a different entry. The schema requires `id` and defines the remaining fields, their types, and which are required. Entry values must not be `null`; an optional field can instead be absent. By default, entry strings, including string elements in arrays, have no leading or trailing whitespace. A package may relax this rule in its schema where whitespace is meaningful and documents any exceptions in `doc.md`. Validation rejects untrimmed values rather than changing them; empty strings remain allowed. The data supplies the topic-specific identification, destination, or definition needed for lookup. Links stored in entries identify their destination clearly, including the base used to resolve relative paths.

<a id="section-search-and-extraction">
</a>

### Search and Extraction

The package entry point documents the script's prerequisites, invocation, search behavior, output, and exit statuses. The script accepts a search term to find relevant entries and an exact `id` to extract a single entry. Entry results are a top-level JSON array of complete objects, including their identifiers, so output can be used by people or other tools. A successful search or identifier lookup with no matches returns `[]` and exits successfully; a single match is still returned in an array. Errors are reported rather than silently treated as no matches and produce a nonzero exit status, even when partial results are returned. The input data remains newline-delimited JSON. [DES-009](DES-009_NAV_Package_Script_Interface.md) defines the package script interface and its validation and error-handling decisions.

The package defines which fields are searched and how terms are matched. The script resolves its data file relative to the package, so it works regardless of the caller's current directory. Any required external tools are identified in the entry point.

<a id="section-human-navigation-key">
</a>

### Human Navigation Key

The Markdown entry point contains a dichotomous key that guides readers from broad distinctions to individual entries. A stage may offer 2 or more clearly labeled choices. Each choice describes an observable distinction and leads to another labeled stage or to 1 or more entry identifiers; a reader can follow the stages without executing the script. A terminal choice with multiple identifiers provides enough distinguishing information to select the intended entry.

Every entry is reachable through at least 1 route, and every terminal identifier resolves to an entry in `entries.jsonl`. The key explains how to retrieve the full entry by identifier using `search.sh`. Choices and routes are updated when entries change so that neither missing entries nor stale identifiers remain.

<a id="section-design-analysis">
</a>

## Design Analysis

The point at which tables become too long for human navigation depends on judgment and has no fixed row limit. Authors may make inconsistent format choices, leaving readers with unwieldy tables or unnecessary package complexity. The package layout, search interface, and key have not yet been evaluated through use with collections of different sizes.

Maintaining the key and data together requires review: missing or stale routes can make entries inaccessible or point to invalid identifiers. The key is called dichotomous but permits more than 2 choices at a stage; this terminology may lead authors to assume different structures and needs clarification.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types, common elements, and file naming. |
| [DES-009 NAV Package Script Interface](DES-009_NAV_Package_Script_Interface.md) | Designs the package search script interface. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Indexes project documents by type. |