<a id="section-ref-003-style-source-reuse-research">
</a>

# REF-003 Style Source Reuse Research

This reference summarizes the provenance and identified reuse terms of style sources for maintainers considering a starter release.

<a id="section-summary">
</a>

## Summary

A 2026-11-30 review found license and attribution information for several source snapshots in `ref/`, but did not clear every file or embedded asset for redistribution. Citations support traceability; they do not themselves grant permission to reproduce source material. This is a preliminary source review, not a legal opinion or a complete derivative-work assessment.

The repository does not currently declare a license for its own material. Third-party terms do not grant rights to the project's original work. Conversely, a project license would not by itself clear third-party copies, quotations, or adaptations.

<a id="section-source-snapshots">
</a>

## Source Snapshots

The [source inventory](../ref/README.md) records upstream locations and pinned versions. Its notices and the individual source files should be checked alongside the applicable license before distribution.

| Source | Identified terms and review limits |
| --- | --- |
| [Google documentation guide](https://github.com/google/styleguide/tree/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide) | The guide is identified as CC BY 3.0 and code samples as Apache 2.0. Local credit and CC license text are present; check the Apache license text and applicable notices for copied code samples. |
| [Red Hat modular documentation](https://github.com/redhat-documentation/modular-docs/tree/8c77a75295affc4748f1f6701c070c662fab57a2) | The snapshot is identified as CC BY-SA 4.0. Credit, license information, and change notices apply; distributed adaptations may have ShareAlike obligations. Check embedded images and third-party material separately. |
| [arc42 template](https://github.com/arc42/arc42-template/releases/tag/2026.11.27.2) | The snapshot is identified as CC BY-SA 4.0 and credits its authors. Check the logo and the diagram described as based on ISO 25010:2023 for separate rights. |
| [Microsoft style guide](https://github.com/MicrosoftDocs/microsoft-style-guide/tree/c6945c32294e845a84b192a094fb1b7c2c452a6a) | The documentation is identified as CC BY 4.0 and code samples as MIT. Local license files and a copyright notice are present; retain applicable notices and attribution. |
| [GOV.UK publishing guidance](https://github.com/alphagov/govuk-content-publishing-guidance/tree/dee0a28327d57b3de8eaa756d9736dc8a7126a87) | The local inventory identifies Crown copyright under the Open Government Licence 3.0 and MIT terms for code. The [license](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) excludes logos and crests except where integral to a document or dataset; the captured page's crown and any other third-party rights require assessment. |
| [Digital.gov guidance](https://github.com/GSA/digitalgov.gov/tree/4979583206d90ff1707b097454a9b169ca9e95e4) | The repository notice dedicates non-dependency content to CC0 1.0, while the [site policy](https://digital.gov/policies) notes restrictions on some graphics. The captured page includes inline graphics and an image credit; the review did not clear all page components. |

ShareAlike obligations for an adaptation should not be assumed to apply automatically to unrelated works merely because they are in the same repository. The review did not determine whether any project-authored text is an adaptation.

<a id="section-government-pdfs-and-online-sources">
</a>

## Government PDFs and Online Sources

The [instruction-style research](../ref/instructions-style/instruction-style.md) identifies downloaded FAA and NASA documents. The review found no explicit blanket downstream license in the text scanned for the 3 FAA PDFs or 2 NASA PDFs. The NASA KSC guide says it is approved for public release with unlimited distribution; that statement alone does not establish rights for every incorporated item. FAA's human-factors standard cites earlier sources and names a contractor editor in the full standard.

[U.S. government copyright guidance](https://www.usa.gov/government-copyright) distinguishes federal employee works from potentially protected contractor and third-party material. [NASA's reuse notice](https://sti.nasa.gov/disclaimers) also cautions that public release does not necessarily transfer rights. Authorship, incorporated material, marks, and applicable international rights remain to be checked before distributing the PDFs.

Other sources, including the Rust RFC template, AWS architectural decision record guidance, APA, and Rust API guidance, are cited online rather than mirrored as those pages. Their page-specific redistribution rights were not assessed. A link does not establish permission to add a copy.

<a id="section-citations-and-project-text">
</a>

## Citations and Project Text

[REF-001](REF-001_Language_Standards_Research.md), [REF-002](REF-002_Procedure_Language_Standards_Research.md), [DES-003](DES-003_Language_Standards.md), and [DES-010](DES-010_Procedure_Language_Standards.md) identify sources and distinguish research from project choices. REF-001 and REF-002 also contain short attributed quotations. The review did not determine whether each quotation or paraphrase may be redistributed under a particular license or exception, or whether any wording constitutes an adaptation.

Removing the `ref/` snapshots from a release would reduce the copied material but would not itself resolve rights in quotations or adaptations elsewhere. The source citations also retain useful context when external guidance and project choices differ.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-011 Documentation Starter Design](DES-011_Documentation_Starter_Design.md) | Describes the proposed starter and its unresolved reuse decisions. |
| [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md) | Records findings and citations for prose and source-comment guidance. |
| [REF-002 Procedure Language Standards Research](REF-002_Procedure_Language_Standards_Research.md) | Records findings and citations for procedure guidance. |

<a id="section-sources">
</a>

## Sources

The links in the source table identify the reviewed upstream snapshots. The [local inventory](../ref/README.md) and its source-specific notices identify local copies and their recorded terms. The government copyright and NASA reuse links above provide context for the unresolved PDF rights.