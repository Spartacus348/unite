<a id="section-ops-004-contributing-and-maintaining">
</a>

# OPS-004 Contributing and Maintaining

This procedure guides contributors and maintainers through preparing and reviewing a repository change.

<a id="section-entry-conditions">
</a>

## Entry Conditions

A code or documentation change has been proposed and its subject is understood well enough to identify affected material.

<a id="section-exit-conditions">
</a>

## Exit Conditions

- The design, implementation, and affected documentation agree, or outstanding gaps and failures are reported with the change.
- Applicable verification has been run, and its results are recorded with the change.
- The change has been reviewed for scope and does not overwrite others' existing work.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

| Type | Brief Description | Affected Step |
| --- | --- | --- |
| Caution | [Editing can overwrite others' uncommitted changes](#section-caution-existing-work) | Entire procedure |

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| Git and a shell | Inspect existing changes. | 1 | Installed on the operator's system |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locate designs and procedures. | 2, 3 | `docs/` |
| [OPS-001](OPS-001_Creating_a_Document.md), [OPS-002](OPS-002_Editing_a_Document.md), and [OPS-003](OPS-003_Retiring_a_Document.md) | Create, edit, or retire documents. | 3, 4 | `docs/` |
| [OPS-005 Running Repository Checks](OPS-005_Running_Repository_Checks.md) | Runs the documentation, NAV package, and project-specific checks, and reviews the diff. | 5 | `docs/` |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Existing changes | Uncommitted changes present before editing, with their authors. | 1 | 3–5 |
| Affected material | Designs, implementation, and documentation relevant to the change. | 2 | 3–6 |
| Check results | Checks run and any unresolved failures. | 5 | 6 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root. To record something with the change, write it in the commit message. If the project uses review requests, also write it in the request description.

<a id="section-caution-existing-work">
</a>

### Existing Work Caution

**Caution:** Editing files with someone else's uncommitted changes can overwrite work Git cannot restore. Inspect the worktree before editing. If an affected file has changes you did not make, agree with their author before continuing. If their changes are lost, stop and notify the author.

1. Run `git status --short`. Record existing changes and identify their authors before editing affected files.
2. Use [NAV-001](NAV-001_Table_Of_Contents.md) to find the relevant designs, references, and procedures. Read their scope and design status; identify the code and documentation affected by the change.
3. If the change adds or alters a design decision, record or revise the relevant DES document before changing the implementation. Use [OPS-001](OPS-001_Creating_a_Document.md) to create a document or [OPS-002](OPS-002_Editing_a_Document.md) to edit one. Return here when the document procedure is complete.
4. Make the change and update affected documentation and design status. Use OPS-001 to create, OPS-002 to edit, or [OPS-003](OPS-003_Retiring_a_Document.md) to retire a document; return here when each procedure is complete.
5. Run the checks by following [OPS-005](OPS-005_Running_Repository_Checks.md). Return here with the check results when it is complete.
6. Review the result:
   1. Check that the change is in scope and that affected design status and documentation match the result.
   2. Record unresolved gaps and the check results with the change.
   3. Check each [Exit Condition](#section-exit-conditions). If one is not met, return to the step that produces it. Otherwise, the procedure is complete.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-012 Contribution and Maintenance Design](DES-012_Contribution_and_Maintenance_Design.md) | Defines the workflow and its limits. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locates designs and document procedures. |
| [OPS-001 Creating a Document](OPS-001_Creating_a_Document.md) | Creates and indexes a document. |
| [OPS-002 Editing a Document](OPS-002_Editing_a_Document.md) | Changes an existing document. |
| [OPS-003 Retiring a Document](OPS-003_Retiring_a_Document.md) | Retires a document no longer needed. |
| [OPS-005 Running Repository Checks](OPS-005_Running_Repository_Checks.md) | Verifies the change. |