<a id="section-des-001-documentation-design">
</a>

# DES-001 Documentation Design

This document describes how project documentation is organized for contributors and readers.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Document types | [TMP-DES](templates/TMP-DES.md), [TMP-REF](templates/TMP-REF.md), [TMP-NAV](templates/TMP-NAV-1.md), [TMP-OPS](templates/TMP-OPS.md), and [TMP-USR](templates/TMP-USR.md) provide document skeletons. |
| Dedicated document-type designs | [DES-002](DES-002_Design_Document_Design.md), [DES-005](DES-005_Reference_Document_Design.md), [DES-006](DES-006_Navigation_Document_Design.md), [DES-007](DES-007_Developer_Instructions_Document_Design.md), and [DES-008](DES-008_User_Instructions_Document_Design.md) cover DES, REF, NAV, OPS, and USR. |
| Navigation | [NAV-001](NAV-001_Table_Of_Contents.md) indexes documents by type. |
| Common elements and file names | A 2026-11-30 review checked the documents in `docs/` and the [project overview example](../examples/PROJECT_OVERVIEW.md) against this design. File names follow the patterns and are numbered without gaps, and Companion Documents and Sources sections are in order. The review corrected the [NAV-001](NAV-001_Table_Of_Contents.md) title and the multi-sentence or fragmentary opening descriptions of [DES-002](DES-002_Design_Document_Design.md), [DES-003](DES-003_Language_Standards.md), [NAV-002](NAV-002_Glossary.md), and [NAV-003](NAV-003_Acronyms.md). Templates leave the title and description for authors to supply. |
| Heading link targets | The same review found explicit, unique `section-` targets before every heading except in the exempt DES-004. It added the missing targets to the project overview example. |
| Retiring documents | [OPS-003](OPS-003_Retiring_a_Document.md) implements the process. [NAV-001](NAV-001_Table_Of_Contents.md#section-retired-documents) lists no retired documents, so the process has not been exercised. |

The same review checked each document type against its dedicated design. Its findings on repeated check steps, the final OPS-004 step, the scope of REF-003, and the DES-009 requirements have been addressed. Documentation-first practice cannot yet be assessed: `src/` contains only a placeholder program.

<a id="section-purpose">
</a>

## Purpose

Users and developers need information relevant to this software to be easy to find. If code becomes the definition of the software's behavior, the distinction between design and implementation becomes blurred. In addition, users new to the software need to be able to use the software well and have access to its features without being an expert in the code.

<a id="section-requirements">
</a>

## Requirements

This design covers the organization and common elements of project-authored documentation, including documents in formats other than Markdown. It does not govern the content of third-party material or specify the detailed layout of each document type. Its readers include users looking for guidance and developers recording or reviewing the software's design.

1. Readers must be able to identify a document's subject and purpose and distinguish its kind of information from other kinds.
2. Readers must be able to find relevant documents and navigate to related information and specific sections.
3. Readers must be able to search for information using terms that describe its subject.
4. Documents of the same kind must have a recognizable, consistent layout.
5. Software design decisions must be documented before their implementation so that the implementation can be checked against the design.
6. Documents should remain focused on their subjects without fragmenting related information into unnecessary stubs.
7. External reference information must be distinguishable from developer-generated design and be available for reference.
8. Instructions must identify their intended starting point and goal and provide detail appropriate to their intended audience.

<a id="section-design">
</a>

## Design

<a id="section-document-types">
</a>

### Document Types

Documents are organized into 6 types: a template (TMP) type and 5 informative types:
1. Design (DES)
2. Reference (REF)
3. Navigation (NAV)
4. Developer instructions (OPS)
5. User instructions (USR)

Template documents will hold the skeleton layout of each other doc type. The function of each of the informative types will be described in dedicated design documents.

Design documents store the requirements and design of a specific aspect of the software. They should be focused. When a document begins covering multiple design aspects or grows too detailed, splitting it into separate documents is a matter of judgment. Each document stands on its own within its topic and level of detail, referring to related documents when it reaches outside that scope.

Reference documents hold information that is not developer-generated, but is still important for users to know. They should be easy to refer to and kept separate from developer-generated facts. Like design documents, reference documents should be focused and not grow too large.

Navigation documents aid in navigation for a specific topic. They primarily consist of lookups and links to other documents. [DES-006](DES-006_Navigation_Document_Design.md#section-scope-and-format-selection) defines table and package formats for collections of different sizes.

Developer instructions are step-by-step guides for developers and code-involved parties to achieve a specific goal from a specific starting point. They assume enough expertise to discourage a non-expert from carrying out actions whose consequences they do not understand, while giving qualified operators enough detail that they do not need to know the precise procedure by heart.

User instructions, like developer instructions, guide a user from a specific starting point to a specific goal. Their assumed expertise and level of detail are appropriate to the intended user and task.

<a id="section-finding-information">
</a>

### Finding Information

Navigation documents provide subject-based lookups and links, including a table of contents organized by document type. Descriptive titles, file names, headings, and subject terminology help readers find information by browsing or text search. For a format whose contents cannot be searched as text, a searchable navigation document can describe and link to it. Links between documents and sections lead readers to related detail without requiring it to be repeated.

<a id="section-design-and-implementation">
</a>

### Design and Implementation

Design decisions are recorded in design documents before the corresponding code is written or changed. When implementation reveals that a design needs to change, the design is revised before the corresponding implementation change. A design document's status identifies its implementation and known gaps, allowing readers to see where the documented design is not yet fully reflected in the code.

<a id="section-document-headers">
</a>

### Document Headers

Document headings should support links to specific sections. Linking between sections and documents is encouraged to allow for the discoverability of information, and to minimize the amount of repeated information.

Each Markdown heading has an explicit HTML anchor immediately before it, separated from the heading by a blank line. The opening and closing anchor tags occupy separate lines so Markdown renders them as an HTML block rather than an empty paragraph. The anchor uses an `id` beginning with `section-`, followed by a lowercase, hyphen-separated description of the heading. IDs are unique within each document; a numeric suffix distinguishes repeated headings. Once published, an ID is retained when its heading is renamed so existing links continue to work. Renderer-generated heading fragments remain available separately.

DES-004 is an exception: it is a dense guide for language-model ingestion, not human-oriented navigation. It contains no explicit heading anchors or links to other documents or sections, and other documents should link to it as a whole rather than to its headings. Its compact format may omit the standard design-document sections and companion table. DES-003 remains the authoritative language standard when the guide omits detail or differs from it.

<a id="section-common-documentation-elements">
</a>

### Common Documentation Elements

This subsection describes common elements of project documents.

<a id="section-title">
</a>

#### Title

Each document should have a title that matches the file name. Under each title should be a brief, single-sentence description of the document to provide a quick relevance check.

<a id="section-companion-documents-table">
</a>

#### Companion Documents Table

This table lists documents with a specific relationship to the document's subject. For example, a design may rely on an outside tool, or an instruction set might rely on a design. A language standard or template that applies generally to every document of a type does not need to be listed as a companion. The table has 2 columns: a link to the companion, and a brief description of how it is relevant.

<a id="section-sources-table">
</a>

#### Sources Table

A document may include a Sources table listing its sources and their relevance. When present, it is placed in a Sources section at the bottom of the document, after Companion Documents. The Sources section may also contain citation definitions, including footnotes, without a table.

<a id="section-file-names">
</a>

### File Names

File names should be short but descriptive. Informative Markdown documents use `ABC-###_Descriptive_Name.md`, where `ABC` is the document type and `###` is a sequential number. Documents should be numbered sequentially within their type, with no gaps except for retired documents. Templates use `TMP-ABC.md`, where `ABC` identifies the document type.

<a id="section-retiring-documents">
</a>

### Retiring Documents

If a document is no longer relevant, it should be retired. Retired documents are moved to `docs/retired/` and are not deleted, as they may still be referenced by other documents. A retired document keeps its identifier, file name, and anchor IDs, and its identifier is not reused. Its content is no longer maintained.

A retired document is marked by a notice immediately below its opening description: `**Retired:** YYYY-MM-DD. REASON`, followed by a link to the document that supersedes it, if any. Links within the retired document are updated to resolve from its new location.

Links to a retired document from current documents are updated to its new path when they refer to it as a historical record. A current document that relies on the retired document for current information instead links to the superseding document or drops the reference. NAV-001 moves the document's entry to its Retired Documents table.

<a id="section-design-analysis">
</a>

## Design Analysis

The boundary between a focused document and too many short documents depends on judgment. Excessive splitting can force readers through many links, while insufficient splitting can make information hard to find. Navigation and search depend on useful titles, terminology, and maintained links; this design does not establish a measurable threshold for ease of discovery. Representative lookup tasks could help evaluate that balance.

The expertise assumed by developer instructions may deter unqualified action, but it is not an access control or a guarantee against harm. The retirement process has not been exercised on an identified retired document. Moving a document breaks links to it from outside the repository, and links from current documents must be found by search. The design-first process also provides no explicit path for urgent fixes, which may delay a correction or leave the design temporarily out of sync if bypassed.

The documentation design and procedures were not written for parallel development. Sequential numbering and the single table of contents assume 1 change at a time, so contributors working on separate branches can reserve the same identifier or make conflicting index edits. These collisions appear only when the changes are combined, and no reservation or conflict-resolution process is defined.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [TMP-DES](templates/TMP-DES.md) | Template for Design Documents |
| [TMP-REF](templates/TMP-REF.md) | Template for Reference Documents |
| [TMP-NAV](templates/TMP-NAV-1.md) | Template for Navigation Documents |
| [TMP-OPS](templates/TMP-OPS.md) | Template for Operations Documents |
| [TMP-USR](templates/TMP-USR.md) | Template for User Documentation |

