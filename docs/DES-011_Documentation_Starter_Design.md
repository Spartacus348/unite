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
| License and distribution scope | [LICENSE](../LICENSE) dedicates project-authored material under CC0 1.0; the README states that `ref/` is excluded. [REF-003](REF-003_Style_Source_Reuse_Research.md) records the source terms, and the [project text check](#section-project-text-check) found no graphics or remaining quotations. |
| Adoption procedure | Not yet implemented. |
| Language flexibility | DES-003 and DES-004 no longer contain Rust-specific guidance; the starter has not been evaluated with another programming language. |

<a id="section-purpose">
</a>

## Purpose

A project adopting this documentation system needs to distinguish reusable conventions from this repository's project-specific content and understand the work needed to maintain its own documentation.

<a id="section-requirements">
</a>

## Requirements

This design covers the starter's entry point, license, distribution scope, adoption guidance, and project overview example. It does not define an adopting project's policies.

1. Readers must be able to find the documentation without depending on a lengthy root README.
2. Adopters must be able to identify the starter's assumptions, customize it, and verify the resulting documentation.
3. Adopters must be able to distinguish an example from project policy and record their project's purpose and scope.
4. Reuse guidance must distinguish project-authored material from third-party material and must not imply rights that have not been granted.
5. The starter must not require a particular programming language's coding style.

<a id="section-design">
</a>

## Design

The root `README.md` is a short bridge to [NAV-001](NAV-001_Table_Of_Contents.md) and the starter's current status. It is not a document in the numbered library.

An adoption guide is an OPS procedure for a qualified operator, as defined in [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-qualified-operator). Its entry resources include Git, Python 3, and a shell. It identifies the files to transfer and their dependencies, excludes `ref/`, and guides customization and verification in a destination project.

An example project overview is kept outside the numbered library at `examples/PROJECT_OVERVIEW.md`. It illustrates a DES document made from [TMP-DES](templates/TMP-DES.md), with prompts for purpose, audience, scope, architecture, and links to setup and use. It is not a project policy or a completed document. Adopters create their own numbered design and replace the prompts; detailed designs remain separate.

Project-authored material is dedicated to the public domain under [CC0 1.0](../LICENSE), so adopters may copy, modify, and redistribute it without attribution or notice. The maintainer chose CC0 to permit sharing without retaining ownership. The `ref/` directory holds third-party source copies used to research the style guides. Those copies keep their own terms and are not part of the starter, so CC0 does not apply to them.

[DES-003](DES-003_Language_Standards.md) and [DES-004](DES-004_Language_Standards_Dense.md) contain no language-specific coding rules. A project records its own language-specific conventions separately.

<a id="section-design-analysis">
</a>

## Design Analysis

Excluding `ref/` removes the third-party copies and their unresolved rights questions from the starter. [REF-003](REF-003_Style_Source_Reuse_Research.md) reviews the use of the sources without distributing them. This repository still keeps those copies for research; publishing it with them would require establishing the rights to the FAA and NASA PDFs and to some images and embedded assets in the captured pages, or removing the copies first.

CC0 cannot waive rights in any third-party wording that project text might closely adapt. The [project text check](#section-project-text-check) did not compare project wording with each source.

Project documents and the root [AGENTS.md](../AGENTS.md) link to upstream sources rather than to `ref/`, so excluding it leaves no broken links. The adoption procedure and an end-to-end adoption trial remain future work.

The overview example uses a DES layout because it records a project's scope and architecture, but an adopting project may need a separate user-facing introduction. The example has not been evaluated with a project using another programming language.

<a id="section-project-text-check">
</a>

### Project Text Check

On 2026-11-30, a review scanned project-authored Markdown files, excluding `ref/` and build output, for images, embedded graphics, diagrams, block quotations, and quoted wording.

| Finding | Result |
| --- | --- |
| Images, embedded graphics, and diagrams | None found. |
| Block quotations | None found. |
| Quoted source wording | Two sentences in [REF-001](REF-001_Language_Standards_Research.md#section-examples-comments-and-maintenance) and two passages in [REF-002](REF-002_Procedure_Language_Standards_Research.md#section-placement-conflict) were replaced with paraphrase or removed. |
| Remaining quotation marks | These enclose single terms under discussion, such as allow list and See also; quoted titles of cited sections; and values in JSON examples. None reproduces source wording. |

The check did not compare project wording with each source to detect close paraphrase. In particular, it did not compare the document templates with the [arc42 template](https://github.com/arc42/arc42-template) or [Red Hat modular documentation](https://github.com/redhat-documentation/modular-docs), both CC BY-SA 4.0. Common section names and general layouts are unlikely to be protected expression, but that conclusion has not been established for these templates.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types and design-first practice. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the OPS audience and layout. |
| [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md) | Records the source context for the language standards. |
| [REF-003 Style Source Reuse Research](REF-003_Style_Source_Reuse_Research.md) | Records the source terms and their effect on use without distribution. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Provides the documentation entry point. |