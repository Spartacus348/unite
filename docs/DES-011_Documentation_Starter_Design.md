<a id="section-des-011-documentation-starter-design">
</a>

# DES-011 Documentation Starter Design

This document describes the documentation starter for maintainers preparing it for use in other projects.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Root entry point | [README.md](../README.md) links to the library and records the starter's status. |
| Overview example | [Project overview example](../examples/PROJECT_OVERVIEW.md) illustrates the DES layout. |
| Reuse research | [REF-003](REF-003_Style_Source_Reuse_Research.md) records a preliminary review; reuse terms and a distributable file set have not been established. |
| Adoption procedure | Not yet implemented. |
| Language flexibility | Rust-specific guidance remains in DES-003 and DES-004; its treatment in a generic release is undecided. |

<a id="section-purpose">
</a>

## Purpose

A project adopting this documentation system needs to distinguish reusable conventions from this repository's project-specific content and understand the work needed to maintain its own documentation.

<a id="section-requirements">
</a>

## Requirements

This design covers the starter's entry point, adoption guidance, and project overview example. It does not choose a license or define an adopting project's policies.

1. Readers must be able to find the documentation without depending on a lengthy root README.
2. Adopters must be able to identify the starter's assumptions, customize it, and verify the resulting documentation.
3. Adopters must be able to distinguish an example from project policy and record their project's purpose and scope.
4. Reuse guidance must distinguish project-authored material from third-party material and must not imply rights that have not been granted.
5. The starter must not require a particular programming language's coding style.

<a id="section-design">
</a>

## Design

The root `README.md` is a short bridge to [NAV-001](NAV-001_Table_Of_Contents.md) and the starter's current status. It is not a document in the numbered library.

An adoption guide is an OPS procedure for a qualified operator, as defined in [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-qualified-operator). Its entry resources include permission to reuse the selected materials, Git, Python 3, and a shell. It identifies the files to transfer and their dependencies, preserves applicable notices, and guides customization and verification in a destination project. It does not instruct readers to copy material before its rights and distribution scope are settled.

An example project overview is kept outside the numbered library at `examples/PROJECT_OVERVIEW.md`. It illustrates a DES document made from [TMP-DES](templates/TMP-DES.md), with prompts for purpose, audience, scope, architecture, and links to setup and use. It is not a project policy or a completed document. Adopters create their own numbered design and replace the prompts; detailed designs remain separate.

Adopters assess language-specific rules before adopting them. In particular, [DES-003](DES-003_Language_Standards.md) and [DES-004](DES-004_Language_Standards_Dense.md) contain Rust-specific guidance. A project may choose its own language-specific conventions rather than treating those rules as universal.

<a id="section-design-analysis">
</a>

## Design Analysis

The repository does not yet declare a license for its own material or an approved distribution set. [REF-003](REF-003_Style_Source_Reuse_Research.md) records a preliminary source review and unresolved third-party rights. An adoption procedure cannot promise a reusable copy until the rights holder resolves those questions. The procedure and an end-to-end adoption trial remain future work.

The overview example uses a DES layout because it records a project's scope and architecture, but an adopting project may need a separate user-facing introduction. The example has not been evaluated with a project using another programming language.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types and design-first practice. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the OPS audience and layout. |
| [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md) | Records the source context for the language standards. |
| [REF-003 Style Source Reuse Research](REF-003_Style_Source_Reuse_Research.md) | Records source reuse terms and unresolved rights questions. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Provides the documentation entry point. |