<a id="section-ref-003-style-source-reuse-research">
</a>

# REF-003 Style Source Reuse Research

This reference summarizes how the project may use external style sources without distributing them, for maintainers preparing the starter for release.

<a id="section-summary">
</a>

## Summary

The project uses external style guides as research. Its documents link to the sources, cite them, and state their findings in project wording. The starter does not distribute copies of the sources; [DES-011](DES-011_Documentation_Starter_Design.md) records that decision and the [CC0 1.0](../LICENSE) dedication for project-authored material.

The identified licenses attach their conditions to sharing copies or adaptations of the licensed material. Reading a source, linking to it, and expressing its ideas independently do not share that material. Attribution notices, license text, and ShareAlike terms therefore do not apply to project text unless that text copies or adapts protected expression.

A 2026-11-30 check found no graphics and no quotations in project-authored files. This is a preliminary review, not a legal opinion or a textual similarity analysis.

<a id="section-use-without-distribution">
</a>

## Use Without Distribution

U.S. copyright law does not protect ideas, procedures, processes, systems, methods of operation, concepts, or principles, regardless of how a work expresses them ([17 U.S.C. §102(b)](https://www.copyright.gov/title17/92chap1.html#102)). Style rules such as numbering every list item or placing a warning before the action it concerns are ideas of this kind. Their wording, and possibly their selection and arrangement, can be protected.

The Creative Commons 4.0 licenses state that they do not apply where an exception or limitation to copyright covers a use, and that their ShareAlike condition applies to adapted material that the licensee shares ([CC BY-SA 4.0, §§2(a)(2) and 3(b)](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en)). The [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) and [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/legalcode) attribution conditions likewise concern distribution of the work or adaptations. Project documents that cite a source and restate its guidance in independent wording are therefore outside these conditions. Close paraphrase that follows a source's structure and phrasing could still be an adaptation.

Citations are not a license requirement for independent expression. The project keeps them so readers can trace findings, check currency, and distinguish external guidance from project choices, as [DES-005](DES-005_Reference_Document_Design.md#section-sources-and-context) requires.

<a id="section-project-text-check">
</a>

## Project Text Check

On 2026-11-30, the review scanned project-authored Markdown files, excluding the local source copies and build output, for images, embedded graphics, diagrams, block quotations, and quoted wording.

| Finding | Result |
| --- | --- |
| Images, embedded graphics, and diagrams | None found. |
| Block quotations | None found. |
| Quoted source wording | Two sentences in [REF-001](REF-001_Language_Standards_Research.md#section-examples-comments-and-maintenance) and two passages in [REF-002](REF-002_Procedure_Language_Standards_Research.md#section-placement-conflict) were found. They have been replaced with paraphrase or removed; the surrounding text already stated the findings. |
| Remaining quotation marks | These enclose single terms under discussion, such as allow list and See also; quoted titles of cited sections; and values in JSON examples. None reproduces source wording. |

The check did not compare project wording with each source to detect close paraphrase. In particular, it did not compare document templates with the [arc42 template](https://github.com/arc42/arc42-template) or [Red Hat modular documentation](https://github.com/redhat-documentation/modular-docs), both CC BY-SA 4.0. Common section names and general layouts are unlikely to be protected expression, but that conclusion was not established for these templates.

<a id="section-source-terms">
</a>

## Source Terms

The table records the terms identified for each source and their effect on citation and independent restatement. Pinned versions identify the content reviewed.

| Source | Identified terms | Effect on use without distribution |
| --- | --- | --- |
| [Google documentation guide](https://github.com/google/styleguide/tree/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide) | Guide CC BY 3.0; code samples Apache 2.0. | Citation and independent restatement impose no license conditions. |
| [Red Hat modular documentation](https://github.com/redhat-documentation/modular-docs/tree/8c77a75295affc4748f1f6701c070c662fab57a2) | CC BY-SA 4.0. | ShareAlike applies only to shared adapted material. |
| [arc42 template](https://github.com/arc42/arc42-template/releases/tag/2026.11.27.2) | CC BY-SA 4.0. | ShareAlike applies only to shared adapted material. |
| [Microsoft style guide](https://github.com/MicrosoftDocs/microsoft-style-guide/tree/c6945c32294e845a84b192a094fb1b7c2c452a6a) | Documentation CC BY 4.0; code samples MIT. | Citation and independent restatement impose no license conditions. |
| [GOV.UK publishing guidance](https://github.com/alphagov/govuk-content-publishing-guidance/tree/dee0a28327d57b3de8eaa756d9736dc8a7126a87) | Crown copyright under the [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/); code MIT. | The license conditions concern use of the information itself; citation and independent restatement do not reuse it. |
| [Digital.gov guidance](https://github.com/GSA/digitalgov.gov/tree/4979583206d90ff1707b097454a9b169ca9e95e4) | Repository content CC0 1.0; the [site policy](https://digital.gov/policies) restricts some graphics. | No conditions apply; the project uses no Digital.gov graphics. |
| FAA [Order 1000.36A](https://www.faa.gov/documentLibrary/media/Order/FAA_Order1000.36A.pdf), [Writing User-Friendly Documents](https://www.faa.gov/sites/faa.gov/files/about/initiatives/plain_language/articles/writing_user_friendly_doc.pdf), and [HFDS chapter 15](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) | No explicit license found. Federal employee works generally lack U.S. copyright, but contractor and incorporated material may be protected ([USA.gov](https://www.usa.gov/government-copyright)). | Citation and independent restatement do not depend on the copyright status. |
| NASA [KSC-DF-107 Revision F](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf) and [NAII 1450.3](https://nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1450_3_.pdf) | KSC-DF-107 is approved for public release with unlimited distribution; [NASA's reuse notice](https://sti.nasa.gov/disclaimers) says public release does not necessarily transfer rights. | Citation and independent restatement do not depend on the copyright status. |
| Other cited pages, including the [Rust RFC template](https://github.com/rust-lang/rfcs/blob/master/0000-template.md), [AWS ADR guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html), APA, and the Australian Style Manual | Page-specific terms were not assessed; [AWS IP terms](https://aws.amazon.com/legal/aws-ip-license-terms) restrict copying AWS content. | Linking and independent restatement do not copy the pages. |

<a id="section-local-copies">
</a>

## Local Copies

This repository keeps copies of several sources in `ref/` for research. They are not part of the starter, and project documents no longer link to them. An earlier review found that rights to redistribute the FAA and NASA PDFs, and some images and embedded assets in rendered pages, had not been established. Publishing this repository with those copies would require resolving those questions, or removing the copies first.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-011 Documentation Starter Design](DES-011_Documentation_Starter_Design.md) | Describes the starter, its license, and its distribution scope. |
| [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md) | Records findings and citations for prose and source-comment guidance. |
| [REF-002 Procedure Language Standards Research](REF-002_Procedure_Language_Standards_Research.md) | Records findings and citations for procedure guidance. |

<a id="section-sources">
</a>

## Sources

The source table links to each reviewed upstream version. The statute, Creative Commons legal code, Open Government Licence, and government copyright notices linked above support the conclusions about use without distribution.
