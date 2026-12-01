<a id="section-nav-002-glossary">
</a>

# NAV-002 Glossary

This document defines technical terms common to the project documentation, for contributors and readers.

<a id="section-purpose">
</a>

## Purpose
This document serves as the glossary for technical terms common to this documentation. It is kept in alphabetical order.

<a id="section-glossary">
</a>

## Glossary

| Term | Description |
| --- | --- |
| Anchor ID | The stable link target placed before a heading or notice. Procedures keep anchor IDs unchanged so links continue to work. See [DES-001](DES-001_Documentation_Design.md#section-document-headers). |
| Caution | A notice for possible damage to systems, equipment, or data, including consequential security or service impacts. See [DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard). |
| Collected resources | Resources an OPS procedure collects during its steps and keeps for later steps. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-collected-resources). |
| Combine | The search script option that joins the argument-filter group and the file-filter group with AND or OR. See [DES-009](DES-009_NAV_Package_Script_Interface.md#section-command-interface). |
| Companion document | A document with a specific relationship to another document's subject, listed in its Companion Documents table. See [DES-001](DES-001_Documentation_Design.md#section-companion-documents-table). |
| Dense language standard | [DES-004](DES-004_Language_Standards_Dense.md), a compact form of DES-003 written for language-model ingestion rather than human navigation. See [DES-001](DES-001_Documentation_Design.md#section-document-headers). |
| Design document (DES) | A document type that records the requirements and design of one aspect of the software. See [DES-001](DES-001_Documentation_Design.md#section-document-types) and [DES-002](DES-002_Design_Document_Design.md). |
| Design portion | A part of a design listed in a Partially implemented Design Status table with its implementing files. See [DES-002](DES-002_Design_Document_Design.md#section-design-status-section). |
| Design Status | The section of a design document that states whether the design is Implemented or Partially implemented, and by which files. See [DES-002](DES-002_Design_Document_Design.md#section-design-status-section). |
| Design-first | The practice of recording or revising a design before the implementation changes. See [DES-001](DES-001_Documentation_Design.md#section-design-and-implementation). |
| Developer instructions (OPS) | A document type that guides a qualified operator through a focused project task. See [DES-001](DES-001_Documentation_Design.md#section-document-types) and [DES-007](DES-007_Developer_Instructions_Document_Design.md). |
| Document type | One of the 6 categories of project documents: TMP, DES, REF, NAV, OPS, and USR. See [DES-001](DES-001_Documentation_Design.md#section-document-types). |
| Entry | A record in a NAV package's `entries.jsonl`, identified by its `id`. See [DES-006](DES-006_Navigation_Document_Design.md#section-package-format). |
| Entry conditions | The situation that calls for an OPS procedure and the prerequisites for starting it. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-entry-conditions). |
| Entry resources | Resources and prerequisites an operator needs before starting an OPS procedure. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-entry-resources). |
| Exit conditions | The observable state after an OPS procedure completes successfully. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-exit-conditions). |
| Filter source | Where a NAV package search filter comes from: a command-line argument or a saved filter file. See [DES-009](DES-009_NAV_Package_Script_Interface.md#section-command-interface). |
| Hazard | A consequential, credible failure mode or risk that a procedure identifies and responds to. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-procedure). |
| Identifier | A document's type prefix and sequential number, such as `DES-001`. It is never reused, even after retirement. See [DES-001](DES-001_Documentation_Design.md#section-file-names). |
| Implemented | The Design Status category for a design whose implementation is complete. See [DES-002](DES-002_Design_Document_Design.md#section-design-status-section). |
| Implementing file | A file listed in Design Status as carrying out a design. See [DES-002](DES-002_Design_Document_Design.md#section-design-status-section). |
| NAV package | A NAV document in package format: a `doc.md` entry point with entry data, a schema, and a search script. See [DES-006](DES-006_Navigation_Document_Design.md#section-package-format). |
| Navigation document (NAV) | A document type that provides lookups and links for a focused topic. See [DES-001](DES-001_Documentation_Design.md#section-document-types) and [DES-006](DES-006_Navigation_Document_Design.md). |
| Normal path | The steps of a procedure that run when no failure occurs. It ends or skips any recovery steps that follow it. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-procedure). |
| Notice | A warning or caution placed before the action it applies to. See [DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard). |
| Partially implemented | The Design Status category for a design with only some portions implemented, listed in a table. See [DES-002](DES-002_Design_Document_Design.md#section-design-status-section). |
| Placeholder | An identified stand-in in a procedure, such as `TERM`, that the operator replaces with a real value. See [DES-010 P1](DES-010_Procedure_Language_Standards.md#section-p1-write-direct-complete-actions). |
| Procedure-wide notice | A notice at the start of a Procedure that applies to every step. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-procedure). |
| Qualified operator | The person an OPS procedure assumes: able to use Git, Markdown, and a shell, and familiar with NAV-001 and DES-001. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-qualified-operator). |
| Recovery | Steps that restore a known state after a failure, kept outside the notice that links to them. See [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-procedure) and [DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard). |
| Reference document (REF) | A document type that holds external information, kept separate from project decisions. See [DES-001](DES-001_Documentation_Design.md#section-document-types) and [DES-005](DES-005_Reference_Document_Design.md). |
| Retired document | A document that is no longer maintained, moved to `docs/retired/` with its identifier and anchor IDs kept. See [DES-001](DES-001_Documentation_Design.md#section-retiring-documents). |
| Schema | The JSON Schema in a NAV package's `schema.json` that defines and validates its entries. See [DES-006](DES-006_Navigation_Document_Design.md#section-package-format). |
| Template (TMP) | A document type that holds the skeleton layout of another type. See [DES-001](DES-001_Documentation_Design.md#section-document-types). |
| User instructions (USR) | A document type that guides end users through a focused task without assuming development experience. See [DES-001](DES-001_Documentation_Design.md#section-document-types) and [DES-008](DES-008_User_Instructions_Document_Design.md). |
| Warning | A notice for possible injury or death. See [DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard). |

<a id="section-companion-documents">
</a>

## Companion Documents
| Document | Description |
| --- | --- |
| [NAV-003 Acronyms](NAV-003_Acronyms.md) | Glossary of Acronyms |