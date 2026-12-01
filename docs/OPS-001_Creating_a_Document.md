<a id="section-ops-001-creating-a-document">
</a>

# OPS-001 Creating a Document

This procedure guides contributors who know a document's subject through creating a project document of any type and adding it to the documentation library.

<a id="section-entry-conditions">
</a>

## Entry Conditions

A topic needs to be recorded and may need a new document, because no document covers it or because it has become distinct from the document that does.

<a id="section-exit-conditions">
</a>

## Exit Conditions

Select 1:

- A new document is part of the library:
  - The document is at `docs/TYPE-NUMBER_DESCRIPTIVE_NAME.md`, or a NAV package is at `docs/NAV-NUMBER_DESCRIPTIVE_NAME/`, with an identifier no current or retired document uses.
  - Its title matches its file name, and its opening sentence identifies its readers and purpose.
  - Every section required by its type design is present and either filled in or states that none applies, with no template instructions or example entries left.
  - [NAV-001](NAV-001_Table_Of_Contents.md) links to it from the table for its type.
  - `docs/templates/` is unchanged.
  - The checks in [OPS-005](OPS-005_Running_Repository_Checks.md) report their expected results.
- No document is created because the topic belongs in an existing document, and the operator has been directed to [OPS-002](OPS-002_Editing_a_Document.md) to edit that document.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

| Type | Brief Description | Affected Step |
| --- | --- | --- |
| Caution | [Parallel development can produce duplicate identifiers and conflicting index entries](#section-caution-parallel-development) | Entire procedure |
| Caution | [Moving the new document can overwrite an existing document](#section-caution-overwrite) | Step 8 |

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| Git | Check the move and run the recovery. | 8, [Overwrite Recovery](#section-overwrite-recovery) | Installed on the operator's system |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Lists current documents by type and retired documents. | 1, 4, 11 | `docs/NAV-001_Table_Of_Contents.md` |
| Documents directories | Contain the current and retired document files. | 1, 4, 8 | `docs/` and `docs/retired/` |
| Templates | Provide the starting skeleton for each type. | 3, 6 | `docs/templates/` |
| Type designs and [DES-003 Language Standards](DES-003_Language_Standards.md) | Define each type's layout and the language. NAV-001 lists the type designs. | 3, 9–11 | `docs/` |
| [OPS-002 Editing a Document](OPS-002_Editing_a_Document.md) | Edits an existing document. | 1, 4, 11 | `docs/OPS-002_Editing_a_Document.md` |
| [OPS-005 Running Repository Checks](OPS-005_Running_Repository_Checks.md) | Runs the documentation and NAV package checks and reviews the diff. | 12 | `docs/OPS-005_Running_Repository_Checks.md` |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Related document | The existing document the topic is split from, if any. | 1 | 11 |
| Document type | The type of the new document: DES, REF, NAV, OPS, or USR. | 2 | 3, 4, 5, 10, 11 |
| Template | The template file or package directory to copy. | 3 | 6 |
| Document ID | The new document's identifier, `TYPE-NUMBER`. | 4 | 5, 9, 11 |
| Document name | The new file name, `TYPE-NUMBER_DESCRIPTIVE_NAME.md`, or the package directory name, `NAV-NUMBER_DESCRIPTIVE_NAME`. | 5 | 7, 8, 9, 11 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root. Uppercase code spans such as `TYPE`, `NUMBER`, and `DOCUMENT_NAME` are placeholders for the collected values; `TERM` is a search term.

<a id="section-caution-parallel-development">
</a>

### Parallel Development Caution

**Caution:** Documents of the same type created on separate branches can receive the same identifier and conflicting NAV-001 rows. The collision appears only when the branches are combined. Create documents one at a time on 1 branch, or agree on identifiers with other contributors before step 4. If a collision is found, stop and resolve it with the other contributor. This procedure cannot recover from a collision, because it does not cover renumbering a document.

1. Search the NAV-001 descriptions, and run `grep -ril TERM docs` for terms that describe the topic. Select 1:
   - If an existing document covers the topic and the topic fits its scope, follow [OPS-002](OPS-002_Editing_a_Document.md) instead. Do not continue.
   - If no document covers the topic, continue to step 2.
   - If a document covers the topic but the topic has become distinct enough to stand on its own, as described in [DES-001](DES-001_Documentation_Design.md#section-document-types), record that document as the related document and continue to step 2.
2. Select the [document type](DES-001_Documentation_Design.md#section-document-types): DES, REF, NAV, OPS, or USR. If the topic crosses type lines, split it into focused documents, create 1 per run of this procedure, and link them to each other.
3. Select the template for the document type. For NAV, first select the format by whether readers can scan the collection as tables, following [DES-006](DES-006_Navigation_Document_Design.md#section-scope-and-format-selection). Select 1:
   - DES: `docs/templates/TMP-DES.md`
   - REF: `docs/templates/TMP-REF.md`
   - NAV in the table format: `docs/templates/TMP-NAV-1.md`
   - NAV in the package format: the `docs/templates/TMP-NAV-2/` directory
   - OPS: `docs/templates/TMP-OPS.md`
   - USR: `docs/templates/TMP-USR.md`
4. Reserve the document ID. Find the highest number used for the type in each of these places:
   - the type's table in NAV-001
   - the Retired Documents table in NAV-001
   - the file and directory names in `docs/`
   - the file and directory names in `docs/retired/`

   The new number is 1 more than the highest number found, written with 3 digits, such as `011`. If the type has no documents, use `001`. If NAV-001 and the directories disagree, use the highest number from all 4 places and correct NAV-001 by following [OPS-002](OPS-002_Editing_a_Document.md).
5. Select a short descriptive name with words in title case separated by underscores, such as `Creating_a_Document`, following [DES-001](DES-001_Documentation_Design.md#section-file-names). Record the document name: `TYPE-NUMBER_DESCRIPTIVE_NAME.md` for a file, or `NAV-NUMBER_DESCRIPTIVE_NAME` for a NAV package directory.
6. Copy the template within `docs/templates/`. For a NAV package, copy the whole `TMP-NAV-2` directory.
7. Rename the copy to the document name. Check that the original template is still present.

<a id="section-caution-overwrite">
</a>

### Overwrite Caution

**Caution:** Moving the renamed copy onto an existing file or directory with the same name replaces that document. Uncommitted changes to the replaced document cannot be recovered. Complete step 8.1 before moving. If a document was replaced, follow [Overwrite Recovery](#section-overwrite-recovery); it stops the procedure if the replaced contents cannot be restored.

8. Move the renamed copy from `docs/templates/` to `docs/`:
   1. Run `ls docs/DOCUMENT_NAME`. Check that it reports that no such file or directory exists. If it exists, do not move the copy. Return to step 4 to reserve a different ID and to step 5 to record the new document name, skip step 6, and rename the existing copy in step 7.
   2. Run `mv -n docs/templates/DOCUMENT_NAME docs/`.
   3. Check that `docs/DOCUMENT_NAME` exists and that `git status --short docs/templates` reports nothing. For a NAV package, also check that `test -x docs/DOCUMENT_NAME/search.sh` exits with status 0; if it does not, run `chmod +x docs/DOCUMENT_NAME/search.sh`.
9. Replace the template's title and top anchor, and add the opening, following [DES-001](DES-001_Documentation_Design.md#section-title). For a NAV package, edit `doc.md`.
   1. Replace the template title, such as `# TMP-OPS`, with `# TYPE-NUMBER TITLE`, where `TITLE` is the descriptive name with spaces in place of underscores.
   2. Replace the anchor ID above the title, such as `section-tmp-ops`, with `section-` followed by the title in lowercase with hyphens in place of spaces, such as `section-ops-001-creating-a-document`.
   3. Below the title, add a 1-sentence description that identifies the document's readers and purpose. For a NAV package, keep the existing sentence that links to the package files.
10. Fill in the sections, following the type design and [DES-003](DES-003_Language_Standards.md). Replace or remove all template instructions and example entries. Keep each required section, and state that none applies when a section has no content. Select 1:
    - DES: Follow [DES-002](DES-002_Design_Document_Design.md#section-layout).
    - REF: Follow [DES-005](DES-005_Reference_Document_Design.md#section-design).
    - NAV in the table format: Follow [DES-006](DES-006_Navigation_Document_Design.md#section-table-format).
    - NAV in the package format: Follow [DES-006](DES-006_Navigation_Document_Design.md#section-package-format) and [DES-009](DES-009_NAV_Package_Script_Interface.md).
    - OPS: Follow [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-design) and [DES-010](DES-010_Procedure_Language_Standards.md#section-design).
    - USR: Follow [DES-008](DES-008_User_Instructions_Document_Design.md#section-design) and [DES-010](DES-010_Procedure_Language_Standards.md#section-design). TMP-USR is incomplete, so add any missing sections in the order DES-008 gives.
11. Add the document to the library:
    1. In NAV-001, add a row to the table for the document type, in identifier order, following the [table of contents layout](DES-006_Navigation_Document_Design.md#section-table-of-contents-layout): `| [TYPE-NUMBER TITLE](DOCUMENT_NAME) | DESCRIPTION |`, where `DESCRIPTION` briefly states what the document covers. For a NAV package, link to `NAV-NUMBER_DESCRIPTIVE_NAME/doc.md`.
    2. If a related document was recorded in step 1, edit it by following [OPS-002](OPS-002_Editing_a_Document.md) to link to the new document and remove content the new document now covers.
12. Run the checks:
    1. Follow [OPS-005](OPS-005_Running_Repository_Checks.md). Return here when it is complete.
    2. Check each item in the [Exit Conditions](#section-exit-conditions). If an item is not met, return to the step that produces it.
    3. The procedure is complete. Do not continue to Overwrite Recovery.

<a id="section-overwrite-recovery">
</a>

### Overwrite Recovery

1. Run `git restore -- docs/DOCUMENT_NAME` to restore the replaced document to its last committed state. Check that `git status --short docs/DOCUMENT_NAME` reports nothing. If the replaced document was never committed or had uncommitted changes, those contents cannot be restored; stop and notify the document's owner.
2. Return to step 4, reserve a different ID, and continue from there. The renamed copy was consumed by the move, so step 6 creates a new copy.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types, common elements, and file naming. |
| [DES-006 Navigation Document Design](DES-006_Navigation_Document_Design.md#section-table-of-contents-layout) | Defines the NAV-001 layout used when adding entries. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Indexes project documents. |
| [OPS-002 Editing a Document](OPS-002_Editing_a_Document.md) | Applies when the topic belongs in an existing document or a related document needs links. |
| [OPS-005 Running Repository Checks](OPS-005_Running_Repository_Checks.md) | Runs the checks for the new document. |
