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
| Git, Python 3, and a shell | Inspect changes and run documentation checks. | 1, 5, 6 | Installed on the operator's system |
| Project toolchain | Run verification appropriate to changed code. | 5 | The affected component's instructions and configuration |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locate designs and procedures. | 2, 3 | `docs/` |
| [OPS-001](OPS-001_Creating_a_Document.md), [OPS-002](OPS-002_Editing_a_Document.md), and [OPS-003](OPS-003_Retiring_a_Document.md) | Create, edit, or retire documents. | 3, 4 | `docs/` |
| Documentation checker | Check Markdown and local links. | 5 | `scripts/check_docs.py` |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Affected material | Designs, implementation, and documentation relevant to the change. | 2 | 3–6 |
| Verification results | Checks run and any unresolved failures. | 5 | 6 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root.

<a id="section-caution-existing-work">
</a>

### Existing Work Caution

**Caution:** Editing files with someone else's uncommitted changes can overwrite work Git cannot restore. Inspect the worktree before editing. If an affected file has changes you did not make, agree with their author before continuing. If their changes are lost, stop and notify the author.

1. Run `git status --short`. Record existing changes and identify their authors before editing affected files.
2. Use [NAV-001](NAV-001_Table_Of_Contents.md) to find the relevant designs, references, and procedures. Read their scope and design status; identify the code and documentation affected by the change.
3. If the change adds or alters a design decision, record or revise the relevant DES document before changing the implementation. Use [OPS-001](OPS-001_Creating_a_Document.md) to create a document or [OPS-002](OPS-002_Editing_a_Document.md) to edit one. Return here when the document procedure is complete.
4. Make the change and update affected documentation and design status. Use OPS-001 to create, OPS-002 to edit, or [OPS-003](OPS-003_Retiring_a_Document.md) to retire a document; return here when each procedure is complete.
5. Verify the change. If a check fails and cannot be corrected, record the failure and its impact for review:
   1. For documentation changes, run `python3 scripts/check_docs.py docs` and check for `No issues found.`
   2. For code changes, run the tests or other checks appropriate to the affected component. Record the commands and results.
   3. Run `git diff --check` and check that it reports nothing.
6. Review `git diff` and `git status --short`, including any new files. Check that the change is in scope, existing work is intact, and affected design status and documentation match the result. Record unresolved gaps and verification results with the change. The procedure is complete.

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