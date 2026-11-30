<a id="section-des-003-language-standards">
</a>

# DES-003 Language Standards

This document defines language and comment-writing standards for the project. It is for contributors who write or review documentation and source comments. Source footnotes distinguish external guidance from project choices.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Selected markup checks | [check_docs.py](../scripts/check_docs.py) checks local links, heading fragments, footnotes, and trailing whitespace in Markdown. |
| Remaining language standards | Application across project documentation and source comments has not been comprehensively assessed. |

<a id="section-purpose">
</a>

## Purpose

These standards make project documentation clear, concise, precise, and consistent for its intended readers.

<a id="section-requirements">
</a>

## Requirements

This design applies to project documentation, including Markdown, generated application programming interface (API) documentation, and examples, as well as comments that ship with the software. It also covers editorial review comments. External research and its context are recorded in [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md).

1. Readers must be able to identify a document's audience and purpose and understand the information they need for its subject or task.
2. Language must be clear, concise, precise, consistent, inclusive, and accessible to its intended readers.
3. Documentation and comments must accurately describe relevant behavior, constraints, and safe use, and remain current as the software changes.
4. Examples and navigation must support readers in finding and understanding relevant information.
5. Writing standards must not alter exact code, API identifiers, commands, literal input, official names, or direct quotations.
6. Contributors must be able to distinguish external source guidance from project choices.

<a id="section-design">
</a>

## Design

The following rules are the project language standard. Their footnotes identify supporting sources and project choices. Sentence-length and paragraph-length thresholds are review prompts, not automatic limits. REF-001 provides research context; it does not override these rules.

<a id="section-l1-establish-the-reader-and-purpose">
</a>

### L1. Establish the Reader and Purpose

Make the title and opening identify the intended reader and explain what the page covers or helps them do. Assume developers are experts in the language the tool is written in, but explain library-specific concepts and context a new reader needs. [^1]

<a id="section-l2-prefer-direct-simple-precise-language">
</a>

### L2. Prefer Direct, Simple, Precise Language

Use the shortest familiar wording that preserves technical meaning. Prefer concrete verbs, name actors when useful, and remove vague modifiers, filler, and needless noun clusters. Do not replace precise technical terms with less accurate everyday words. [^2]

Avoid word-shortening contractions. Use American English spellings except in official names and direct quotations. Use a serial comma in lists of 3 or more items. Use numerals in ordinary prose unless grammar requires otherwise. Format dates as `YYYY-MM-DD`. [^3]

Use Merriam-Webster as the default reference for established American English word forms and compound hyphenation. Use semicolons sparingly, only when they make a relationship or complex list clearer. [^4] [^5]

<a id="section-l3-keep-prose-concise-without-removing-needed-detail">
</a>

### L3. Keep Prose Concise Without Removing Needed Detail

Lead with the result, decision, or action readers need. Remove repetition and stale or irrelevant material, and split dense passages when that improves understanding. Keep information needed to use an API, understand a constraint, or safely complete a task. Review sentences over 25 words and paragraphs over 5 sentences for clarity, but do not reject them solely for their length. [^6]

<a id="section-l4-use-terminology-consistently">
</a>

### L4. Use Terminology Consistently

Use a single term for each concept. Prefer established software terminology when it is precise and likely to be understood. [^7]

Expand an acronym unfamiliar to the intended reader at its first useful mention on each page. Record common special terms in [NAV-002 Glossary](NAV-002_Glossary.md) and acronyms in [NAV-003 Acronyms](NAV-003_Acronyms.md). Link to a definition when helpful, not at every occurrence. Latin abbreviations such as `e.g.` and `i.e.` are acceptable when readers are likely to understand them. [^8]

Prefer clear, neutral wording such as “allow list” and “block list” in prose, but preserve exact API names, commands, filenames, and values. [^9]

<a id="section-l5-make-actions-and-requirements-unambiguous">
</a>

### L5. Make Actions and Requirements Unambiguous

Prefer active voice when it clarifies the actor and action. Use passive voice when the actor is unknown, unimportant, or less useful than the result. [^10]

Use gerund phrases for procedure titles and imperative sentences for steps. Separate prerequisites, steps, and verification where relevant, and keep each step focused on a single action where practical. [^11]

State whether behavior is required, recommended, or optional without implying a guarantee that the software does not provide. [^12]

<a id="section-l6-structure-text-for-scanning-and-navigation">
</a>

### L6. Structure Text for Scanning and Navigation

Use descriptive, front-loaded headings that state a topic or action, not questions. Use title case for headings except Rustdoc headings, which follow the external Rust documentation convention in [L14](#section-l14-use-a-consistent-title-case-reference). Maintain a logical heading hierarchy. [^13] [^14]

Use lists for parallel items or steps and tables for genuinely comparable data. Use descriptive link text, place links near the information they support, and keep any “See also” section short and curated. [^15]

<a id="section-l7-make-prose-and-markup-accessible">
</a>

### L7. Make Prose and Markup Accessible

Use semantic heading levels and make each link's purpose clear from its text. Do not rely on visual direction alone to identify content or controls, or on formatting as a substitute for structure. Use interaction verbs that work with different input methods. [^16]

Provide concise, useful alt text for informative images, and make essential image information available as text. Avoid putting text in images. [^17]

Spell out prose words rather than using symbols when a screen reader may misread them. [^18]

Use code spans for API identifiers and literal input. Format replaceable values as uppercase code spans, such as `API_TOKEN` for a token the reader must supply, and identify them as placeholders to replace. Make clear that placeholders are not literal values to copy unchanged. [^19]

<a id="section-l8-make-examples-useful-and-accurate">
</a>

### L8. Make Examples Useful and Accurate

Use examples to clarify a real task, edge case, or unfamiliar behavior. Start with a simple useful case, state non-obvious requirements, and make expected results visible. Test code examples and check them against the documented API. [^20]

<a id="section-l9-write-source-comments-for-information-the-code-cannot-express">
</a>

### L9. Write Source Comments for Information the Code Cannot Express

Use inline comments for intent, rationale, invariants, constraints, or non-obvious consequences that are not clear from the code. Prefer a better name or simpler code over a comment that merely narrates an obvious operation. [^21]

For public API documentation comments, describe the observable contract and how to use it, including relevant arguments, return values, restrictions, and gotchas. Review generated documentation for accuracy and usefulness. Keep comments accurate when behavior changes. [^22]

<a id="section-l10-keep-editorial-review-comments-specific-and-actionable">
</a>

### L10. Keep Editorial Review Comments Specific and Actionable

When reviewing a change, identify the wording or reader problem and, when possible, suggest a concrete alternative. Keep review feedback about proposed text separate from rules for comments that ship in source code. [^23]

<a id="section-l11-keep-markdown-readable-as-source-and-when-rendered">
</a>

### L11. Keep Markdown Readable as Source and When Rendered

Use simple, consistent Markdown that remains easy to read and maintain in source form. Number ordered-list items explicitly and consecutively rather than using repeated `1.` markers. [^24]

Review rendered output for semantic structure, clear links, and accessibility; readable source alone does not guarantee accessible output. [^25]

<a id="section-l12-give-an-overview-before-deeper-detail">
</a>

### L12. Give an Overview Before Deeper Detail

When a behavior or concept is complex or unfamiliar, begin with a concise, usable overview or example before deeper technical detail. Keep the overview accurate and retain the details readers need to use the library correctly. [^26]

<a id="section-l13-maintain-documentation-with-the-software">
</a>

### L13. Maintain Documentation with the Software

Review relevant documentation when software changes. Update inaccurate guidance, remove stale or redundant material, and clearly identify content retained only as historical context. [^27]

<a id="section-l14-use-a-consistent-title-case-reference">
</a>

### L14. Use a Consistent Title-Case Reference

For non-Rustdoc headings and titles, use American Psychological Association (APA) Style, 7th edition, title case. Capitalize the first word and the first word of a subtitle. Capitalize the first word after a colon, em dash, or end punctuation. Capitalize major words and words of 4 or more letters. Capitalize both parts of a hyphenated major word, such as “Self-Report.” Lowercase articles, short conjunctions, and prepositions of 3 letters or fewer unless APA's positional and compound-word rules require capitals. Preserve proper names and exact API spelling. Consult APA guidance for edge cases rather than improvising exceptions. [^28]

Rustdoc headings follow the external Rust documentation conventions, not this local title-case rule. Use the prescribed section names and capitalization exactly, such as `# Errors`, `# Panics`, `# Safety`, and `# Examples`. In headings, spelling out numbers below 10 is acceptable but not required. [^29]

<a id="section-l15-capitalize-and-punctuate-list-items-by-their-form">
</a>

### L15. Capitalize and Punctuate List Items by Their Form

Begin complete-sentence list items with a capital letter and end each with a period. Begin single-word items and sentence fragments with a lowercase letter unless a proper name or exact identifier requires different capitalization. Do not add terminal punctuation to fragments or single-word items. Keep items parallel in grammatical form. [^30]

<a id="section-l16-document-rust-api-failure-and-safety-behavior">
</a>

### L16. Document Rust API Failure and Safety Behavior

For public Rust APIs, document errors, panics, and safety requirements when applicable. Use rustdoc headings `# Errors`, `# Panics`, and `# Safety` as applicable. A `# Safety` section for an unsafe function explains the invariants its caller must uphold. Document relevant panic conditions without cataloging every conceivable panic from caller-supplied logic. [^31]

<a id="section-l17-avoid-dense-noun-strings-and-unnecessary-padding">
</a>

### L17. Avoid Dense Noun Strings and Unnecessary Padding

Break up dense strings of nouns when their relationships are unclear. Replace padded phrases with direct verbs or shorter familiar wording when meaning remains clear. Do not shorten phrases if that would obscure technical relationships. [^32]

<a id="section-l18-state-conditions-positively-and-unambiguously">
</a>

### L18. State Conditions Positively and Unambiguously

Prefer positive constructions when they make a condition easier to follow. Avoid double negatives, nested exceptions, and slashes such as “and/or” when spelling out the alternatives is clearer. In prose, write words such as “and” rather than using `&` as a shortcut, except in an official name or exact identifier. Preserve negative wording when it states a real restriction, failure, or safety condition more accurately. [^33]

<a id="section-l19-address-readers-directly-and-inclusively">
</a>

### L19. Address Readers Directly and Inclusively

Use “you” when it makes an instruction or explanation direct, and do not assume a reader's gender. Use concise, neutral terms for people and groups. Preserve official names and exact identifiers. [^34]

<a id="section-l20-use-examples-and-transitions-to-support-understanding">
</a>

### L20. Use Examples and Transitions to Support Understanding

Use relevant examples to clarify complex or unfamiliar behavior. Connect paragraphs when readers could otherwise miss how the next idea relates; use transitions only when they help make that relationship clear. [^35]

<a id="section-l21-use-consistent-quotation-and-emphasis-conventions">
</a>

### L21. Use Consistent Quotation and Emphasis Conventions

Use double quotation marks for ordinary quotations and single quotation marks for quotations nested within them. Avoid italics for emphasis; use wording and structure instead. Use bold sparingly, and do not rely on bold alone to convey essential meaning. These conventions do not alter exact code, literal input, or source quotations. [^36]

<a id="section-design-analysis">
</a>

## Design Analysis

The assumed language expertise may be inappropriate for some audiences; [DES-008](DES-008_User_Instructions_Document_Design.md#section-design) explicitly overrides it for user instructions, but other audiences may also need different assumptions. A review of representative documentation and comments could evaluate whether readers receive enough context.

Many rules require editorial judgment, and automated markup checks cannot establish clarity or accessibility. The practical review burden and consistency of applying the standards across different kinds of content need evaluation.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [NAV-002 Glossary](NAV-002_Glossary.md) | Definitions for technical terms used in project documentation. |
| [NAV-003 Acronyms](NAV-003_Acronyms.md) | Expansions and meanings of acronyms used in project documentation. |
| [REF-001 Language Standards Research](REF-001_Language_Standards_Research.md) | Comparative research and source coverage for this standard. |

<a id="section-sources">
</a>

## Sources

[^1]: Audience and purpose: [Google, “Layout”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#layout); [Red Hat, concept-module guidance](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/module_guidelines-concept.adoc); [GOV.UK, “Understand content design”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-content-design.md); [arc42, requirements overview](https://docs.arc42.org/section-1/). Assuming developer expertise in the tool's implementation language is a project choice.
[^2]: Concise and precise wording: [Google, “Minimum viable documentation”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#minimum-viable-documentation); [Microsoft, “Use simple words”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-simple-words-concise-sentences.md); [GOV.UK, “Clear language”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md); [Digital.gov, “Writing for understanding”](https://digital.gov/guides/plain-language/writing/style).
[^3]: These are project choices selected by the user, not a uniform rule in the references: avoid word-shortening contractions; use American spelling and the serial comma; use numerals in ordinary prose; format dates as `YYYY-MM-DD`. Relevant comparisons include [GOV.UK, contractions](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#be-careful-with-contractions) and [Digital.gov, numbers](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#numbers).
[^4]: [Merriam-Webster Dictionary](https://www.merriam-webster.com/). Using it as the default for established American English forms and compound hyphenation is the project’s selected reference.
[^5]: [GOV.UK, “Semicolons”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#semicolons) advises against semicolons. Using them sparingly when they improve clarity is the user’s project choice, not GOV.UK’s rule.
[^6]: Concision: [Google, “Minimum viable documentation”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/philosophy.md#minimum-viable-documentation); [Microsoft, “Be brief, be bold, be clear”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/scannable-content/index.md#be-brief-be-bold-be-clear); [GOV.UK, sentence and paragraph lengths](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#keep-paragraphs-and-sentences-short); [Red Hat, concept-module guidance](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/module_guidelines-concept.adoc). The 25-word and 5-sentence review prompts adapt GOV.UK's suggestions; they are not hard limits.
[^7]: Consistent, precise terminology: [Microsoft, “Use technical terms carefully”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-technical-terms-carefully.md); [arc42 glossary guidance](https://docs.arc42.org/section-12/).
[^8]: Acronyms and terms: [GOV.UK, “Abbreviations, acronyms and initialisms”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#abbreviations-acronyms-and-initialisms); [Microsoft, technical terms](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-technical-terms-carefully.md); [Digital.gov, “Decrease abbreviations”](https://digital.gov/guides/plain-language/writing/style#decrease-abbreviations). The NAV document assignments, first-use approach, glossary-linking threshold, and Latin-abbreviation exception are project choices.
[^9]: [GOV.UK, “Allow list”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#allow-list); [Google, capitalization](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#capitalization). The exact-name exception preserves literal identifiers rather than changing them to fit prose terminology.
[^10]: [GOV.UK, “Use the active voice”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#use-the-active-voice). The preference and passive-voice exception follow the user’s selected resolution of the source difference.
[^11]: [Red Hat, procedure-module guidance](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/creating_procedure_modules.adoc) and [procedure template](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/files/TEMPLATE_PROCEDURE_doing-one-procedure.adoc); [GOV.UK, clear titles](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-titles.md). Red Hat uses gerund procedure titles; procedural structure and imperative steps are scoped to task instructions.
[^12]: [GOV.UK, “Make requirements clear”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-language.md#make-requirements-clear); the warning not to overstate software guarantees is an application of accurate technical writing.
[^13]: Descriptive headings and hierarchy: [GOV.UK, “Clear structure”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-structure.md); [Google, headings](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#headings).
[^14]: Avoid question-form headings: the user selected GOV.UK’s convention in [clear structure](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-structure.md#break-up-the-text-with-headings); the exception for Rustdoc headings follows the external Rust references cited in [^29] and [^31].
[^15]: Lists, tables, links, and related material: [GOV.UK, “Clear structure”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/clear-structure.md) and [“Add links”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/writing-guidelines/add-links.md); [Microsoft, scannable content](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/scannable-content/index.md); [Google, “Links”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#links). A short, curated “See also” section is the user’s selected compromise between source approaches.
[^16]: [Microsoft, “Writing for all abilities”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/accessibility/writing-all-abilities.md); [GOV.UK, accessibility](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-accessibility.md).
[^17]: Image accessibility: [Digital.gov, accessibility](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#accessibility); [Red Hat, concept template](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/files/TEMPLATE_CONCEPT_concept-explanation.adoc).
[^18]: [Microsoft, “Writing for all abilities”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/accessibility/writing-all-abilities.md); [Digital.gov, symbols](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#symbols).
[^19]: [Google, inline code](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#code); [Microsoft, developer text formatting](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/formatting-developer-text-elements.md), which formats placeholders differently. Code spans and uppercase replaceable placeholders are the user’s project choices.
[^20]: [Microsoft, “Code examples”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/code-examples.md); [Google, “Documentation is the story of your code”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code).
[^21]: [Google, “Documentation is the story of your code”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code); [Microsoft, “Code examples”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/code-examples.md). These sources distinguish explanatory comments from obvious narration.
[^22]: [Google, “Documentation is the story of your code”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code); [Microsoft, “Reference documentation”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/reference-documentation.md). Keeping comments accurate through software changes is a project maintenance requirement informed by this guidance.
[^23]: [Google, Markdown style guide](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md). This entry concerns review feedback, not comments shipped in source code.
[^24]: [Google, Markdown style guide](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md), including [numbered lists](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/style.md#numbered-lists).
[^25]: [Microsoft, “Use content structure and location to communicate”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/accessibility/writing-all-abilities.md#use-content-structure-and-location-to-communicate); [GOV.UK, accessibility](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-accessibility.md).
[^26]: [Google, “Documentation is the story of your code”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#documentation-is-the-story-of-your-code); [Microsoft, “Code examples”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/code-examples.md).
[^27]: [Google, “Update docs with code”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#update-docs-with-code) and [“Delete dead documentation”](https://github.com/google/styleguide/blob/8bdadbb0732b387aaa26f553dd9033484d1a2071/docguide/best_practices.md#delete-dead-documentation); [GOV.UK, “Understand content design”](https://github.com/alphagov/govuk-content-publishing-guidance/blob/dee0a28327d57b3de8eaa756d9736dc8a7126a87/app/writing-to-gov-uk-standards/plan-manage-content/understand-content-design.md).
[^28]: [APA Style, “Title case”](https://apastyle.apa.org/style-grammar-guidelines/capitalization/title-case). Choosing APA 7 over sentence case or Chicago 18 is the user’s project convention, not source consensus.
[^29]: [Rust API Guidelines, C-FAILURE](https://rust-lang.github.io/api-guidelines/documentation.html#c-failure); [The Rustdoc Book, “How to write documentation”](https://doc.rust-lang.org/rustdoc/how-to-write-documentation.html). Rustdoc section names and heading examples take precedence over APA title case. Spelling out heading numbers below 10 is a user-selected permission, not an external requirement.
[^30]: [GOV.UK, “Bullet points and steps”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#bullet-points-and-steps); [Digital.gov, “Bulleted and numbered lists”](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#bulleted-and-numbered-lists); [Red Hat, procedure-module guidance](https://github.com/redhat-documentation/modular-docs/blob/8c77a75295affc4748f1f6701c070c662fab57a2/modular-docs-manual/content/topics/creating_procedure_modules.adoc). Capitalization and punctuation are project choices among differing source conventions.
[^31]: [Rust API Guidelines, C-FAILURE](https://rust-lang.github.io/api-guidelines/documentation.html#c-failure) explicitly covers error, panic, and safety sections; [The Rustdoc Book, “How to write documentation”](https://doc.rust-lang.org/rustdoc/how-to-write-documentation.html) demonstrates `# Panics` and `# Examples`. The guidance says not to document every conceivable caller-provided panic.
[^32]: [Digital.gov, “Avoid noun strings”](https://digital.gov/guides/plain-language/writing/style#avoid-noun-strings) and [“Check your prepositions”](https://digital.gov/guides/plain-language/writing/style#check-your-prepositions); [Microsoft, “Use simple words”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/word-choice/use-simple-words-concise-sentences.md); [GOV.UK, “Plain English”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#plain-english).
[^33]: [Digital.gov, “Use positive language,” “Avoid double negatives,” “Avoid exceptions to exceptions,” and “Avoid slashes”](https://digital.gov/guides/plain-language/writing/style); [Digital.gov, “Symbols”](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md#symbols).
[^34]: [GOV.UK, “Addressing the user”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#addressing-the-user), [“Gender”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#gender), and terminology guidance for [“Allow list”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide#allow-list).
[^35]: [Microsoft, “Code examples”](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/code-examples.md); [Digital.gov, “Use examples”](https://digital.gov/guides/plain-language/writing/style#use-examples).
[^36]: [GOV.UK, “A to Z style guide”](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide); [Microsoft, developer text formatting](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/c6945c32294e845a84b192a094fb1b7c2c452a6a/styleguide/developer-content/formatting-developer-text-elements.md); [Digital.gov, style guide](https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/content/about/style-guide.md). These references use differing conventions; quotation and emphasis rules are the user’s project choices.