<a id="section-ops-001-creating-a-document">
</a>

# OPS-001 Creating a Document

This is the procedure for creating a new document of any kind. The expected operators are people with expertise in the subject matter of the document.

<a id="section-entry-conditions">
</a>

## Entry Conditions

Operators use this document when a new procedure, design, reference, or navigation document needs to be recorded.

<a id="section-exit-conditions">
</a>

## Exit Conditions

The document is properly created and incorporated into the documentation library.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

None.

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| (NAV-001)[NAV-001_Table_Of_Contents.md] | Table of contents document | 2, 5 | At `./docs/NAV-001_Table_of_Contents.md` |
| Write access to the repository | | 3 | |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Document type | The type of document to be created. | 1 | 2, 3, 4 |
| Next Doc ID | The next open ID number for the document to take. | 2 | 3, 4|

<a id="section-procedure">
</a>

## Procedure

1. First, identify the [type of document](DES-001_Documentation_Design.md#section-document-types) to be written. If the topic crosses type lines, use judgment to decide whether to split it into focused documents, and link related documents where useful.
   1. If your document details a designed aspect of the project, create a DES document.
   2. If your document records outside information relevant to the project but not under its control, like a wiki page, create a REF document.
   3. If your document will be primarily holding a table of information, similar to a glossary or table of contents, create a NAV document.
   4. If your document will direct an actor on actions to take, how to respond to a situation, or how to achieve a goal, create either a USR or OPS document. If the topic is related to the use of the software, create a USR document. If the topic is related to development, create an OPS document.
2. Next, identify the next open ID number for that document type from (NAV-001)[NAV-001_Table_Of_Contents.md].
3. Create a copy from the appropriate template, and move it into the `/docs/` folder. Then, rename the file to `[document type]-[###]_[descriptive_name].md`
4. Fill in the template with the relevant information according to the relevant type.
   1. DES: Begin by stating the purpose of the design. Write what need is currently unmet that this design will meet. Then, constrain the design by adding requirements, both positive and negative. With the requirements and purpose laid out, fill the Design section with the design. linking to other relevant documents as necessary. 
   2. REF: Begin by writing the reference information, adding references to the references table. Then, add a summary to the top. Make any relevant links, for example DES and OPS documents where the information is relevant.
   3. NAV: NAV documents are not expected to be made by hand. However, in the case that they are, determine the fields needed for the table, then fill it in with the relevant information.
   4. USR and OPS documents: First write the entry, then exit conditions for the procedure. Then beging the starting and collected resources table as expected. Finally, write the procedure, expanding and filling in the resource tables as they arise in the procedure. 
5. Create an entry in NAV-001 for the new document. 

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Defines document types, common elements, and file naming. |
| [NAV-001 Table of Contents](NAV-001_Table_Of_Contents.md) | Indexes project documents. |