<a id="section-ops-002-editing-a-document">
</a>

# OPS-002 Editing a Document

This procedure guides contributors who know a document's subject through changing an existing project document.

<a id="section-entry-conditions">
</a>

## Entry Conditions

An existing document needs a change, or another procedure directs the operator to edit a document. This procedure does not rename, move, or retire documents; [OPS-003](OPS-003_Retiring_a_Document.md) retires them.

<a id="section-exit-conditions">
</a>

## Exit Conditions

- The change is in the existing document, which keeps its identifier, file name, and existing anchor IDs.
- Documents that describe or link to the changed content agree with it, including the NAV-001 description and any affected design status.
- `python3 scripts/check_docs.py docs` reports `No issues found.`, and `git diff --check` reports nothing.
- Changes that others made before the edit are intact.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

| Type | Brief Description | Affected Step |
| --- | --- | --- |
| Caution | [Editing can overwrite uncommitted changes or break links](#section-caution-existing-content) | Entire procedure |

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| Git and Python 3 | Inspect changes and run checks. | 2, 5, 7 | Installed on the operator's system |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Locates the target and records its description. | 1, 5 | `docs/NAV-001_Table_Of_Contents.md` |
| Type design and [DES-003 Language Standards](DES-003_Language_Standards.md) | Define the target's layout and language. NAV-001 lists the type designs. | 4 | `docs/` |
| NAV package prerequisites | Run a package's validation search. | 6 | The package's `doc.md` |
| [OPS-001 Creating a Document](OPS-001_Creating_a_Document.md) | Creates a document when the change needs its own. | 1 | `docs/OPS-001_Creating_a_Document.md` |
| Documentation check script | Checks Markdown files and local links. | 7 | `scripts/check_docs.py` |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Target document | The existing document or NAV package to change. | 1 | 2–8 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root. `TERM` is a placeholder for the document identifier or an affected anchor ID.

<a id="section-caution-existing-content">
</a>

### Existing Changes Caution

**Caution:** Editing a file that has someone else's uncommitted changes can overwrite them, and Git cannot restore them. Renaming a heading's anchor breaks links to it, including links from outside the repository. Complete step 2 before editing, and keep existing anchor IDs. If others' changes are lost, stop and notify their author.

1. Find the target document in [NAV-001](NAV-001_Table_Of_Contents.md) and read its opening. Select 1:
   - If the change fits the document's scope, continue to step 2.
   - If the change needs its own document, follow [OPS-001](OPS-001_Creating_a_Document.md) instead. Do not continue.
2. Run `git status --short`. If a file you will edit has changes you did not make, agree with their author before you continue.
3. If the change alters a design decision, edit the DES document first, following [DES-001 design-first practice](DES-001_Documentation_Design.md#section-design-and-implementation).
4. Edit the target, following its type design and DES-003. If you rename a heading, keep its anchor ID. For a NAV package, update `entries.jsonl`, `schema.json`, and the key together, and keep entry IDs unchanged.
5. Run `grep -rn TERM docs src scripts` for the identifier and each changed anchor. Update the links, companion tables, NAV-001 description, and design status that no longer match.
6. If the target is a NAV package, run the validation search in its Search Usage section. Check that it returns every entry and exits with status 0.
7. Run the checks:
   1. Run `python3 scripts/check_docs.py docs`. Check that it reports `No issues found.`
   2. Run `git diff --check`. Check that it reports nothing.
   3. Review `git diff`. Check that it contains only your intended changes.
8. Check each [Exit Condition](#section-exit-conditions). If one is not met, return to the step that produces it. If another procedure called this one, return to its calling step. Otherwise, the procedure is complete.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines common document elements and design-first practice. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the OPS layout and the qualified operator. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Indexes project documents. |
| [OPS-001 Creating a Document](OPS-001_Creating_a_Document.md) | Creates a document when the change needs its own. |
