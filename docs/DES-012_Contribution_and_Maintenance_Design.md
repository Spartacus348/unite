<a id="section-des-012-contribution-and-maintenance-design">
</a>

# DES-012 Contribution and Maintenance Design

This document describes the contribution and maintenance workflow for project contributors and maintainers.

<a id="section-design-status">
</a>

## Design Status

Implemented: [OPS-004](OPS-004_Contributing_and_Maintaining.md) provides the contribution and maintenance procedure, and [OPS-005](OPS-005_Running_Repository_Checks.md) provides the shared checks. This repository defines no project-specific checks.

<a id="section-purpose">
</a>

## Purpose

Contributors need an entry point for making changes without overlooking design decisions, affected documentation, or verification. Maintainers need a consistent way to review those changes.

<a id="section-requirements">
</a>

## Requirements

This design covers changes to this repository's code and documentation. It does not establish a hosting platform, approval process, or universal coding style.

1. Contributors must be able to identify relevant design and documentation before changing the implementation.
2. Contributors must be able to select the applicable document procedure and verify changes.
3. Maintainers must be able to assess whether a change, its design, documentation, and verification agree.
4. The workflow must preserve existing work and avoid assuming an approval mechanism that has not been defined.
5. Every procedure that changes the repository must verify the change with the same checks, and a project must be able to add its own checks without editing each procedure.

<a id="section-design">
</a>

## Design

A focused OPS procedure provides a common path for a proposed change, from identifying affected material to reviewing the result. It links to NAV-001 for discovery and to the existing document procedures for creation, editing, and retirement rather than repeating their steps. When a design decision changes, the design is recorded or revised before its implementation, as [DES-001](DES-001_Documentation_Design.md#section-design-and-implementation) specifies.

The procedure includes a review of relevant documentation and design status, verification appropriate to the change, and a final review of the diff. It directs contributors to retain others' work and report unresolved failures. It does not claim that a particular reviewer, branch, issue tracker, or merge policy is required.

Check results and unresolved gaps are recorded in the commit message, because every change has one regardless of hosting. Where a project uses review requests, the same record also goes in the request description.

<a id="section-shared-checks">
</a>

### Shared Checks

A separate OPS procedure runs the checks common to every change. Each procedure that changes the repository calls it at its checks step and resumes when it returns. The shared procedure runs:

1. The documentation checker on all of `docs`, which also catches links broken in documents the change did not edit.
2. `git diff --check`.
3. The validation search of each NAV package the change added, edited, or retired.
4. The project-specific checks, such as tests and linters, listed in a marked section of the procedure.
5. A review of `git diff` and `git status --short` for unintended changes.

An adopting project lists its own check commands and expected results in the project-specific section; until it does, the section states that none are defined. The calling procedure keeps responsibility for its own exit conditions, because they differ between procedures.

<a id="section-design-analysis">
</a>

## Design Analysis

The workflow cannot specify project-specific review ownership or release decisions until those are agreed. Its suitability for contributors unfamiliar with the repository remains untested. The linked procedures assume the qualified operator baseline in DES-007.

This repository's `src/` holds only a placeholder program, so no project-specific checks are defined, and code changes are verified only as the contributor judges appropriate. Running the documentation checker on all of `docs` takes longer than checking only the changed files; the cost for a large library has not been assessed.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines design-first practice and document types. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the OPS audience and layout. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locates designs and document procedures. |
| [OPS-004 Contributing and Maintaining](OPS-004_Contributing_and_Maintaining.md) | Implements the workflow. |
| [OPS-005 Running Repository Checks](OPS-005_Running_Repository_Checks.md) | Implements the shared checks. |