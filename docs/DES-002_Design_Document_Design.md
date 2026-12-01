<a id="section-des-002-design-document-design">
</a>

# DES-002 Design Document Design

This document defines the structure of project design (DES) documents for contributors who write or review them.

<a id="section-design-status">
</a>

## Design Status

Implemented:

| Design Portion | Implementing Files |
| --- | --- |
| Design document layout | [TMP-DES](templates/TMP-DES.md) provides the required section skeleton. Every design document except the exempt DES-004 has the required sections in order, with Sources last where present. |
| Section content and tone | A 2026-11-30 review checked each DES document and the [project overview example](../examples/PROJECT_OVERVIEW.md) for layout, status category, requirements scope, design analysis, and tone. It corrected [DES-009](DES-009_NAV_Package_Script_Interface.md), which had a subsection in Design Status, no context statement, requirements that prescribed its solution, and imperative prose. It moved the example's extra Opening section and corrected [DES-007](DES-007_Developer_Instructions_Document_Design.md) and [DES-010](DES-010_Procedure_Language_Standards.md), whose Design Analysis recorded resolved issues rather than current gaps. |

<a id="section-purpose">
</a>

## Purpose

Developers need to be able to review design decisions and ensure that the project is following the intended design.

<a id="section-requirements">
</a>

## Requirements

This design applies to project design documents and their readers, including contributors who write, implement, and review designs.

1. Readers must be able to identify the problem, scope, requirements, and selected design.
2. Readers must be able to check whether the design satisfies its requirements and whether an implementation follows the design.
3. Readers must be able to distinguish implemented design from unimplemented design and identify known uncertainties and gaps.
4. Design decisions, their consequences, and relevant supporting research must be reviewable without relying on undocumented assumptions.
5. A design must remain focused and provide enough context to understand its topic without unnecessarily duplicating related material.

<a id="section-design">
</a>

## Design

When this document says a DES "should" have some feature, it means that the absence of that feature is acceptable if the author finds it undesirable. Features that a DES document "must" have are required for the design to be considered complete.

Each design document should focus on a single design aspect and stand on its own within its scope of topic and detail. When it begins covering multiple aspects or becomes too detailed, splitting it is a matter of judgment. For example, each document type has a separate design standard instead of a subsection in DES-001. A document refers to related documents when it reaches outside its scope, rather than duplicating their detail or establishing a required hierarchy.

<a id="section-tone">
</a>

### Tone

Except for language standards, design documents use descriptive rather than imperative prose. They explain how a design works instead of directing an author or developer to perform actions.

<a id="section-layout">
</a>

### Layout

Each design document must have Design Status, Purpose, Requirements, Design, Design Analysis, and Companion Documents sections. Design Status must be the first section, following the opening description, so that implementation status is easy to find. Design Status records implementation. Purpose describes the problem the design addresses. Requirements lists the design's concrete requirements. Design explains the design in detail. Design Analysis records the design's known problems, uncertainties, and gaps. Companion Documents contains the table described in [DES-001](DES-001_Documentation_Design.md#section-companion-documents-table); the table may be empty.

DES-004 is the exception to this layout, as described in [DES-001](DES-001_Documentation_Design.md#section-document-headers).

An Alternatives Considered section is optional. When included, it describes the alternatives considered and why they were rejected. It can explain consequential trade-offs without recording every option explored.

Research about external factors used in the design is documented separately in a companion Reference (REF) document, keeping that information separate from design decisions. If no research is needed, no REF document is required. Source links alone do not replace relevant research findings.

Companion Documents is the final section unless the optional Sources section described in [DES-001](DES-001_Documentation_Design.md#section-sources-table) is present, in which case Sources comes last.

<a id="section-design-status-section">
</a>

#### Design Status Section

The Design Status section must identify the implementation status using the following categories. New documents default to Unimplemented; the status must be updated to reflect the actual implementation.

- Unimplemented: no part of the design is implemented.
- Implemented: the design is implemented, and the implementing files are listed or linked.
- Partially implemented: only part of the design is implemented, and a table identifies the relevant design sections or portions and their implementing files, with unimplemented portions marked.

When a design governs a document type, such as REF or OPS documents, Design Status does not list each document of that type. It names the type and records the date of the last review that checked those documents against the design, with any corrections the review made. Templates and other files that implement the design are still listed.

<a id="section-purpose-section">
</a>

#### Purpose Section

The purpose section describes the problem the design addresses. It is intended to be the first section written as a part of the design process.

<a id="section-requirements-section">
</a>

#### Requirements Section

The requirements section expands on the purpose section. It lists the restrictions on the design. Positive requirements define what the design must do, while negative requirements describe what the design must not do.

In addition, the requirements section should describe the scope and context for the design. The scope defines where the design applies and where it does not. The context describes the environment in which the design will be used.

Requirements are inputs to the design process: they describe needs and constraints that remain valid when the design changes, including externally observable behavior. They do not prescribe a solution unless an external constraint requires it. Formats, components, and procedures normally belong in the Design section. For example, a requirement may state that a service stores particular information. Choosing an SQL database to store it is a design decision, unless an external constraint independently requires SQL.

A possible subsection is a list of required interfaces, such as inputs, outputs, and externally mandated formats.

Requirements are linked to an external source when possible.

<a id="section-design-section">
</a>

#### Design Section

The design section explains the design in enough detail to check that it meets the purpose and requirements. It should describe the architecture, components, and their interactions where relevant. It should include implementation details, such as algorithms, data structures, or programming languages, when those details matter to the design. Its structure is free-form to suit the subject.

<a id="section-design-analysis-requirements">
</a>

#### Design Analysis Section

The Design Analysis section must analyze the design's known problems, uncertainties, and gaps, or state that none are known. It is a separate top-level section placed immediately before Companion Documents, rather than a part of Design Status or a subsection of Design. This analysis records limitations, unresolved decisions, and areas needing evaluation so a future revision can address them. It explains their consequences and may suggest future directions where useful; it does not merely summarize the design or its implementation. Document edit history can help readers assess possible staleness against repository changes, but does not by itself establish that the design is current.

<a id="section-use">
</a>

### Use

Ideally, every design decision should be documented in a design document. The motivation for this is to ensure that all design factors are documented and reviewable. Undocumented design decisions become assumptions and the cost and risk of changing them later will be higher.

The design described by a document does not need to be immediately implemented.

<a id="section-design-analysis">
</a>

## Design Analysis

The optional Alternatives Considered section has loose, unevaluated guidance, so authors may omit trade-offs that readers need to assess a decision. The boundary between grouping and splitting concepts also relies on judgment; inconsistent choices can make designs harder to find or understand. Reviewing representative designs could reveal where more specific guidance is needed.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types and how project documentation is organized. |