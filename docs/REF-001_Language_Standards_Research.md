<a id="section-ref-001-language-standards-research">
</a>

# REF-001 Language Standards Research

This reference summarizes external writing and documentation guidance relevant to [DES-003 Language Standards](DES-003_Language_Standards.md).

<a id="section-summary">
</a>

## Summary

The reviewed sources favor writing for the reader, clear and precise language, useful structure, accessible presentation, accurate examples, and maintained documentation. They do not agree on every editorial convention. This reference describes source guidance and its context; DES-003 records the project requirements and resolves differences for this repository.

An earlier working review surveyed selected Google, Red Hat, Microsoft, GOV.UK, Digital.gov, and arc42 material, as well as online title-case and Rust references. The local source collection was retrieved on 2026-11-27, with repository snapshots pinned to upstream revisions. This document draws selectively on that research rather than claiming an exhaustive survey. Government publishing guidance describes its own audience and is not automatically a software-library rule.

<a id="section-reader-purpose-and-clarity">
</a>

## Reader, Purpose, and Clarity

Google's [document layout guidance](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#layout) asks for a short introduction written with a newcomer in mind. Red Hat's [concept guidance](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/module_guidelines-concept.adoc) asks authors to explain what a concept is and why it matters. GOV.UK's [content design guidance](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-content-design.md) starts with user needs. DES-003's assumption of developer expertise in the tool's implementation language is a project choice, not a shared source requirement. These findings inform [L1](DES-003_Language_Standards.md#section-l1-establish-the-reader-and-purpose).

GOV.UK recommends familiar short words but permits specialist terms when needed, with an explanation at first use. Its guidance also recommends no more than 5 sentences per paragraph and trying to split sentences longer than 25 words. [Microsoft's simple-language guidance](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-simple-words-concise-sentences.md) and [Google's documentation best practices](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#minimum-viable-documentation) likewise favor concise, useful wording. DES-003 treats the GOV.UK counts as review prompts, not automatic limits. See [GOV.UK, clear language](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#keep-paragraphs-and-sentences-short). These findings inform [L2](DES-003_Language_Standards.md#section-l2-prefer-direct-simple-precise-language) and [L3](DES-003_Language_Standards.md#section-l3-keep-prose-concise-without-removing-needed-detail).

[Digital.gov's plain-language guidance](https://digital.gov/guides/plain-language/writing/style) recommends breaking up noun strings, replacing unnecessary prepositional phrases, and avoiding double negatives, nested exceptions, and ambiguous slashes. It also recommends positive wording where it improves comprehension. DES-003 retains negative wording when it better expresses a real restriction or safety condition; that qualification is a project application. These findings inform [L17](DES-003_Language_Standards.md#section-l17-avoid-dense-noun-strings-and-unnecessary-padding) and [L18](DES-003_Language_Standards.md#section-l18-state-conditions-positively-and-unambiguously).

<a id="section-terminology-and-reader-address">
</a>

## Terminology and Reader Address

Microsoft recommends using precise technical terms when appropriate and using the same term consistently for the same concept. The [arc42 glossary guidance](https://docs.arc42.org/section-12/) recommends defining important technical and domain terms and avoiding synonyms and homonyms. GOV.UK recommends explaining unfamiliar abbreviations, while [Digital.gov's plain-language guidance](https://digital.gov/guides/plain-language/writing/style#decrease-abbreviations) recommends reducing them. See [Microsoft, technical terms](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-technical-terms-carefully.md) and [GOV.UK, abbreviations](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#abbreviations-acronyms-and-initialisms). These findings inform [L4](DES-003_Language_Standards.md#section-l4-use-terminology-consistently).

GOV.UK recommends addressing readers directly and using gender-neutral language. Its terminology guidance uses “allow list” and “block list”; Google's Markdown guide preserves the capitalization of actual product, tool, and binary names. See [GOV.UK, addressing the user](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#addressing-the-user), [gender](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#gender), and [allow list](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#allow-list), and [Google, capitalization](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#capitalization). DES-003's glossary assignments, first-use approach, allowance for familiar Latin abbreviations, and preservation of exact identifiers are project choices or applications. These findings inform L4 and [L19](DES-003_Language_Standards.md#section-l19-address-readers-directly-and-inclusively).

<a id="section-actions-structure-and-accessibility">
</a>

## Actions, Structure, and Accessibility

[GOV.UK favors active voice](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#use-the-active-voice) but permits passive voice when the outcome matters more than the actor or when it better centers the user. Its [requirement wording](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#make-requirements-clear) distinguishes legal requirements, administrative requirements, and optional actions in its own government context. Red Hat's [procedure modules](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/creating_procedure_modules.adoc) use gerund titles and imperative steps, with optional prerequisites and verification. DES-003 adapts these ideas without adopting GOV.UK's legal word definitions or Red Hat's entire module format. These findings inform [L5](DES-003_Language_Standards.md#section-l5-make-actions-and-requirements-unambiguous).

GOV.UK recommends descriptive headings and clear link text, and cautions against question headings and undifferentiated further-reading lists. Google recommends descriptive headings and links, allows a “See also” section, and reserves tables for genuinely tabular data. See [GOV.UK, clear structure](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-structure.md), [GOV.UK, links](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/add-links.md), and [Google, Markdown guide](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#links). A short curated related-links section is DES-003's compromise, not a universal source rule. These findings inform [L6](DES-003_Language_Standards.md#section-l6-structure-text-for-scanning-and-navigation).

Microsoft's [accessibility guidance](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/accessibility/writing-all-abilities.md) calls for meaningful link text, semantic heading styles, additional context beyond directional cues, and interaction verbs that work with multiple input methods. It warns that screen readers can misread symbols used in place of words. [Digital.gov's image guidance](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#accessibility) asks for concise descriptions and discourages images of text; Red Hat's [concept template](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/files/TEMPLATE_CONCEPT_concept-explanation.adoc) treats images as supplements to text. These findings inform [L7](DES-003_Language_Standards.md#section-l7-make-prose-and-markup-accessible) and [L11](DES-003_Language_Standards.md#section-l11-keep-markdown-readable-as-source-and-when-rendered).

Google uses code spans for text that should be read or entered literally, including code, commands, and filenames. Microsoft uses different [developer-text formatting](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/formatting-developer-text-elements.md) for some identifiers and replaceable values. DES-003's uppercase code-span placeholders and explicit replacement instruction are project choices. See [Google, code](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#code). This informs L7.

<a id="section-examples-comments-and-maintenance">
</a>

## Examples, Comments, and Maintenance

Microsoft's [code-example guidance](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/code-examples.md) recommends meaningful tasks, simple examples before complex ones, requirements and dependencies, expected output, and compiling and testing code. [Google](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code) recommends a brief class or module overview and the simplest use case first. [Digital.gov](https://digital.gov/guides/plain-language/writing/style#use-examples) describes examples and transitions as aids to understanding. These findings inform [L8](DES-003_Language_Standards.md#section-l8-make-examples-useful-and-accurate), [L12](DES-003_Language_Standards.md#section-l12-give-an-overview-before-deeper-detail), and [L20](DES-003_Language_Standards.md#section-l20-use-examples-and-transitions-to-support-understanding).

Google distinguishes meaningful names, inline comments explaining information the code cannot express, and API comments describing the contract, arguments, results, restrictions, and errors. It suggests that documented behavior often warrants a test. Microsoft cautions against obvious example comments and notes that generated reference documentation needs customer-relevant information rather than indiscriminate implementation details. See [Google, documentation and code](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code) and [Microsoft, reference documentation](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/reference-documentation.md). These findings inform [L9](DES-003_Language_Standards.md#section-l9-write-source-comments-for-information-the-code-cannot-express).

Google's [Markdown review guidance](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#better_best) prefers a suggested alternative to a vague review comment. This concerns editorial feedback, not comments shipped with code. The same guide values readable, maintainable source and recommends [consecutive ordered-list numbering](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#numbered-lists). These findings inform [L10](DES-003_Language_Standards.md#section-l10-keep-editorial-review-comments-specific-and-actionable) and L11.

For example, Google writes: “Use fully numbered lists, because it's nicer to read in source” ([numbered lists](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#numbered-lists)). Red Hat writes: “Each step describes one action written in the imperative form” ([procedure modules](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/creating_procedure_modules.adoc)). These short excerpts illustrate the findings above; the links provide the full context.

Google recommends [updating documentation with code](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#update-docs-with-code) and removing dead documentation. GOV.UK's [content design guidance](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-content-design.md) addresses maintaining content and identifying historical material. DES-003 applies these ideas to software documentation and comments. This informs [L13](DES-003_Language_Standards.md#section-l13-maintain-documentation-with-the-software).

<a id="section-rust-api-failure-and-safety">
</a>

## Rust API Failure and Safety

The [Rust API Guidelines, C-FAILURE](https://rust-lang.github.io/api-guidelines/documentation.html#c-failure), recommend `# Errors` and `# Panics` sections for applicable conditions, including trait methods whose implementations may return errors or panic. For an unsafe function, `# Safety` explains all invariants the caller must uphold. The guidance does not require every conceivable panic, especially from caller-provided logic, but advises documenting more cases when in doubt. The [Rustdoc Book](https://doc.rust-lang.org/rustdoc/how-to-write-documentation.html) illustrates Rust documentation sections and examples. These findings inform L9, [L14](DES-003_Language_Standards.md#section-l14-use-a-consistent-title-case-reference), and [L16](DES-003_Language_Standards.md#section-l16-document-rust-api-failure-and-safety-behavior); the exact scope of the repository's requirement is in DES-003.

<a id="section-editorial-differences-and-project-choices">
</a>

## Editorial Differences and Project Choices

The following comparisons explain why the external guidance should not be read as a single uniform style. The project resolutions are summarized for context; DES-003 remains authoritative.

| Topic | External guidance | DES-003 choice |
| --- | --- | --- |
| Contractions | [GOV.UK](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#be-careful-with-contractions) permits some contractions but avoids negative and certain other forms. | Avoid word-shortening contractions. |
| Headings | [Google](https://developers.google.com/style/headings) and [Digital.gov](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#content-titles-and-headers) use sentence case; Digital.gov permits question headings, unlike GOV.UK. [American Psychological Association (APA)](https://apastyle.apa.org/style-grammar-guidelines/capitalization/title-case) supplies a title-case model. | Use APA 7 title case and avoid question headings, with Rustdoc section-name conventions taking precedence. |
| Lists | [Digital.gov](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#bulleted-and-numbered-lists) capitalizes fragment bullets and places complete-sentence list punctuation at the end of the list; [GOV.UK](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#bullet-points-and-steps) has different bullet and step conventions. Red Hat calls for parallel items. | Capitalize and punctuate each complete sentence; use lowercase and no terminal punctuation for fragments, with exceptions for exact names. |
| Numbers and dates | Digital.gov's [numbers and dates](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#numbers) prescribe words for numbers under 10 in prose and expanded dates. | Use numerals in ordinary prose unless grammar requires otherwise, and `YYYY-MM-DD` dates. |
| Serial comma and spelling | Digital.gov's [comma discussion](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#commas) calls for judgment and cites using the serial comma to avoid ambiguity; GOV.UK and US sources have different publishing contexts. | Use a serial comma and American English, with exceptions for official names and quotations; select [Merriam-Webster](https://www.merriam-webster.com/) as the default word-form reference. |
| Semicolons, quotations, and emphasis | [GOV.UK](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#semicolons) advises against semicolons; the reviewed guides differ in quotation and emphasis conventions. | Use semicolons sparingly, double quotation marks for ordinary quotations, single marks for nested quotations, and restrained emphasis. |

This comparison covers L2, L3, L6, L14, [L15](DES-003_Language_Standards.md#section-l15-capitalize-and-punctuate-list-items-by-their-form), and [L21](DES-003_Language_Standards.md#section-l21-use-consistent-quotation-and-emphasis-conventions). APA's online title-case page returned an access challenge during this review; the APA comparison relies on the earlier working review and DES-003 rather than a fresh direct reading. The online Rust and other unpinned pages can change, while the repository-source links above identify specific revisions. No claim is made that every linked page was freshly rechecked online.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-003 Language Standards](DES-003_Language_Standards.md) | Defines the project's language and comment-writing requirements informed by this research. |

<a id="section-sources">
</a>

## Sources

The section-level links above identify the particular passages supporting each finding. Online sources are the original publishers' guidance, not project requirements. Short excerpts are included selectively; linked sources provide the full referenced passages.