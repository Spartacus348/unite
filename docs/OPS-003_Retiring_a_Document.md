<a id="section-ops-003-retiring-a-document">
</a>

# OPS-003 Retiring a Document

This procedure guides contributors who know a document's subject through retiring a project document that is no longer relevant.

<a id="section-entry-conditions">
</a>

## Entry Conditions

A document is no longer relevant, because its subject was removed from the project or another document supersedes it. A document that is still relevant but needs changes is edited by following [OPS-002](OPS-002_Editing_a_Document.md).

<a id="section-exit-conditions">
</a>

## Exit Conditions

- The document is at `docs/retired/`, keeps its identifier, file name, and anchor IDs, and has a retired notice below its opening description.
- NAV-001 lists the document only in its Retired Documents table, with the reason for retirement.
- No current document relies on the retired document for current information. Remaining links to it resolve to `docs/retired/`.
- `python3 scripts/check_docs.py docs` reports `No issues found.`, and `git diff --check` reports nothing.
- Changes that others made before the retirement are intact.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

| Type | Brief Description | Affected Step |
| --- | --- | --- |
| Caution | [Retiring can overwrite uncommitted changes and breaks external links](#section-caution-existing-content) | Entire procedure |

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| Git and Python 3 | Move the document and run checks. | 2, 4, 9 | Installed on the operator's system |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locates the document and lists retired documents. | 1, 7 | `docs/NAV-001_Table_Of_Contents.md` |
| Type designs and [DES-003 Language Standards](DES-003_Language_Standards.md) | Define the layout and language of documents that link to the target. NAV-001 lists the type designs. | 8 | `docs/` |
| [OPS-001](OPS-001_Creating_a_Document.md) and [OPS-002](OPS-002_Editing_a_Document.md) | Move content that is still needed to other documents. | 1 | `docs/` |
| NAV package prerequisites | Run a package's validation search. | 9 | The package's `doc.md` |
| Documentation check script | Checks Markdown files and local links. | 6, 9 | `scripts/check_docs.py` |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Target document | The document or NAV package to retire, with its identifier, title, and file or directory name. | 1 | 2–10 |
| Reason | A brief statement of why the document is retired. | 1 | 5, 7 |
| Superseding document | The document that replaces the target, if any. | 1 | 5, 8 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root. `DOCUMENT_ID` is the target's identifier, such as `DES-011`. `DOCUMENT_NAME` is its file name, or its directory name for a NAV package. `TITLE`, `REASON`, `DESCRIPTION`, and `DATE` are the collected title, reason, NAV-001 description, and current date in `YYYY-MM-DD` format.

<a id="section-caution-existing-content">
</a>

### Existing Changes Caution

**Caution:** Moving or editing a file that has someone else's uncommitted changes can overwrite them, and Git cannot restore them. Complete step 2 before moving or editing. Moving the document also breaks links to it from outside the repository, which this procedure cannot update. If others' changes are lost, stop and notify their author.

1. Find the target document in [NAV-001](NAV-001_Table_Of_Contents.md). Record the reason and the superseding document, if any. Select 1:
   - If the target is a DES document whose design is still implemented, record the design that replaces it, following [DES-001 design-first practice](DES-001_Documentation_Design.md#section-design-and-implementation). Then continue to step 2.
   - If current documents need content that only the target holds, move that content by following [OPS-002](OPS-002_Editing_a_Document.md), or [OPS-001](OPS-001_Creating_a_Document.md) if it needs its own document. Then continue to step 2.
   - Otherwise, continue to step 2.
2. Run `git status --short`. If the target or a file that links to it has changes you did not make, agree with their author before you continue.
3. Run `mkdir -p docs/retired`.
4. Run `git mv docs/DOCUMENT_NAME docs/retired/`. Check that `docs/retired/DOCUMENT_NAME` exists and that `docs/DOCUMENT_NAME` does not.
5. Below the target's opening description, add the retired notice as its own paragraph, following [DES-001](DES-001_Documentation_Design.md#section-retiring-documents): `**Retired:** DATE. REASON`. If a superseding document exists, follow the notice with a link to it, such as `Superseded by [DES-012 New Design](../DES-012_New_Design.md).` For a NAV package, edit `doc.md`. Keep the title and anchor IDs unchanged.
6. Run `python3 scripts/check_docs.py docs/retired/DOCUMENT_NAME`. Correct each reported link to resolve from `docs/retired/`, such as by adding `../` before a current document's file name. Check that it reports `No issues found.` For a NAV package, also update relative links stored in `entries.jsonl`.
7. In NAV-001, remove the target's row from its type table. Add a row to the Retired Documents table, in identifier order: `| [DOCUMENT_ID TITLE](retired/DOCUMENT_NAME) | DESCRIPTION. Retired: REASON |`. For a NAV package, link to `retired/DOCUMENT_NAME/doc.md`.
8. Run `grep -rn DOCUMENT_ID docs src scripts`. For each match outside `docs/retired/` and NAV-001, select 1:
   - If the reference treats the target as a historical record, update its link to the target's path in `docs/retired/`.
   - If the reference relies on the target for current information, link to the superseding document instead, or remove the reference and revise the surrounding text. This includes companion tables and design status.

   Follow the linking document's type design and DES-003, and keep its anchor IDs.
9. Run the checks:
   1. Run `python3 scripts/check_docs.py docs`. Check that it reports `No issues found.`
   2. Run `git diff --check`. Check that it reports nothing.
   3. Review `git diff` and `git status --short`. Check that they contain only the rename and your intended changes.
10. Check each [Exit Condition](#section-exit-conditions). If one is not met, return to the step that produces it. Otherwise, the procedure is complete.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md#section-retiring-documents) | Defines document retirement, the retired notice, and link handling. |
| [DES-006 Navigation Document Design](DES-006_Navigation_Document_Design.md#section-table-of-contents-layout) | Defines the Retired Documents table in NAV-001. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the OPS layout and the qualified operator. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Indexes current and retired documents. |
| [OPS-002 Editing a Document](OPS-002_Editing_a_Document.md) | Edits a document that is still relevant. |
