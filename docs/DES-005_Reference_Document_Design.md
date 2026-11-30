<a id="section-des-005-reference-document-design">
</a>

# DES-005 Reference Document Design

This document defines the reference document type for contributors who write or review project documentation.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Reference document skeleton | [TMP-REF](templates/TMP-REF.md) provides summary, information, companion documents, and sources sections. |
| Reference content and use | [REF-001](REF-001_Language_Standards_Research.md) and [REF-002](REF-002_Procedure_Language_Standards_Research.md) document external language guidance and cite sources. Their full compliance with this design, including scope and source context, has not been assessed. |

<a id="section-purpose">
</a>

## Purpose

Developers and readers need accessible information about external facts that the software interacts with, such as third-party library behavior or external standards. These facts are not designed by the project developers, and embedding their details in design documents would obscure the distinction between external knowledge and project decisions.

<a id="section-requirements">
</a>

## Requirements

This design applies to project-authored REF documents describing external subjects relevant to the software. It does not govern the external sources themselves or prescribe the software's response to those subjects.

1. Readers must be able to identify the external subject and find relevant facts about it.
2. Reference information must be distinguishable from project design decisions.
3. Readers must be able to identify the provenance and applicable context of documented facts where known.
4. Reference information should be organized for lookup and remain focused enough to navigate without unnecessary duplication.

<a id="section-design">
</a>

## Design

<a id="section-content-and-scope">
</a>

### Content and Scope

Reference documents describe facts about subjects outside the project's design, such as an external protocol, standard, service, or library. They contain relevant findings, not just links to sources. Project-specific choices about how the software uses those facts belong in design documents; a REF can link to those documents without restating their decisions.

Each REF focuses on a subject and stands on its own within its topic and level of detail. Related subjects can be linked rather than repeated, and splitting a growing reference is a matter of judgment.

<a id="section-layout">
</a>

### Layout

Reference documents read like wiki pages rather than formal designs or procedural guides. An opening description identifies the subject, and a summary gives readers a quick overview. The information is organized under descriptive headings suited to the subject; the template's [Information section](templates/TMP-REF.md#section-information) is a starting point, not a fixed outline for the facts. Tables, examples, and links may be used where they help readers find or understand information.

The Companion Documents table records specifically related project documents as described in [DES-001](DES-001_Documentation_Design.md#section-companion-documents-table); it may be empty. An optional Sources section follows it at the bottom of the document.

<a id="section-sources-and-context">
</a>

### Sources and Context

Relevant sources are identified so readers can trace facts back to their origin. Citations may appear alongside the facts they support or in the optional Sources section. Where known and relevant, the reference identifies versions, dates, conditions, or limitations that affect whether a fact applies, and distinguishes uncertainty from established information. A source link supplements the documented findings rather than replacing them.

<a id="section-design-analysis">
</a>

## Design Analysis

The appropriate level of detail and the boundary between related reference topics require judgment. Too little detail or excessive splitting can make facts difficult to find and interpret. The layout needs evaluation across reference topics, including whether readers can find facts and trace them to their sources.

External facts can change, and missing source or version context can prevent readers from determining whether a fact still applies. The design does not specify what triggers a reference review when external information changes, so stale facts may remain in use.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001](DES-001_Documentation_Design.md) | Defines document types and common documentation elements. |