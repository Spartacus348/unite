# DES-004 Language Standards Dense

A compact language and comment-writing guide for AI-assisted drafting and review.

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| Selected markup checks | [check_docs.py](../scripts/check_docs.py) checks local links, heading fragments, footnotes, and trailing whitespace in Markdown. |
| AI-assisted drafting and review | Use of the guide and application of its remaining rules have not been comprehensively assessed. |

### Design Analysis

The condensed guide omits details from DES-003, so using it alone can miss qualifications needed for a particular case. It also duplicates rules that can become stale when DES-003 changes; no synchronization process is specified. Comparing representative drafting and review tasks against the full standard could reveal consequential omissions and inform a maintenance approach.

## Purpose

Use this guide when writing or reviewing project documentation, examples, generated API documentation, and source comments. It condenses [DES-003 Language Standards](DES-003_Language_Standards.md), which remains authoritative and provides the full explanations and source citations. Follow DES-003 when this summary omits a detail.

## Requirements

Apply the following rules unless an exact code, identifier, command, literal value, official name, or direct quotation must be preserved.

## Design

### Audience and Prose

- Identify the reader and purpose. Assume developers are experts in the language the tool is written in, but explain library-specific concepts and necessary context.
- Be concise, direct, and precise. Lead with the needed action, result, or decision; use familiar words, concrete verbs, and accurate technical terms. Remove filler, repetition, vague modifiers, and unclear noun strings without losing necessary detail.
- Prefer active voice when it clarifies the actor. Use passive voice when the actor is unknown, unimportant, or less useful than the result. State whether behavior is required, recommended, or optional, and do not imply unsupported guarantees.
- Use neutral, inclusive wording and address the reader as “you” when useful. Prefer positive, unambiguous conditions; avoid double negatives, nested exceptions, and slashes when spelling out the meaning is clearer. Preserve negative wording when it states a restriction, failure, or safety condition more accurately. Write “and” instead of `&` except in official names and exact identifiers.
- Use American English, avoid word-shortening contractions, and use the serial comma. Use numerals in prose unless grammar requires otherwise; format dates as `YYYY-MM-DD`. Use Merriam-Webster for established American English word forms and compound hyphenation. Use semicolons sparingly, only when they improve clarity.
- Use terminology consistently and prefer clear, neutral prose terms such as “allow list” and “block list.” Expand unfamiliar acronyms at first useful mention on each page. Record common terms in [NAV-002 Glossary](NAV-002_Glossary.md) and acronyms in [NAV-003 Acronyms](NAV-003_Acronyms.md); link definitions when helpful. Use Latin abbreviations such as `e.g.` only when readers are likely to understand them.
- Review sentences over 25 words and paragraphs over five sentences for clarity; these are prompts, not limits.

### Headings, Lists, and Links

- Use descriptive, front-loaded topic or action headings, not questions, and maintain a logical hierarchy. Use APA 7 title case for ordinary headings: capitalize the first word, major words, words of four or more letters, both parts of hyphenated major words, and the first word after a colon, em dash, or sentence-ending punctuation. Lowercase articles, short conjunctions, and prepositions of three letters or fewer unless APA rules require capitals. Preserve proper names and exact API spelling. Spelling out numbers below 10 in headings is acceptable.
- Follow Rustdoc heading conventions instead of local title case. Preserve required names exactly, including `# Errors`, `# Panics`, `# Safety`, and `# Examples`.
- Use gerund phrases for procedure titles and imperative sentences for steps. Separate prerequisites, steps, and verification when relevant, and keep each step focused on one action where practical.
- Keep list items parallel. Capitalize complete-sentence items and end each with a period; start fragments and single-word items in lowercase and omit terminal punctuation, except where a proper name or exact identifier requires otherwise. Number ordered-list items consecutively. Use tables only for comparable information.
- Use descriptive link text and place links near the information they support. Keep any “See also” section short and curated.

### Accessibility, Formatting, and Examples

- Keep Markdown simple and consistent, and readable in source and rendered form. Use semantic heading levels and make link purposes clear. Do not rely on visual styling or direction alone; choose interaction verbs that work across input methods, and review rendered output for accessibility.
- Provide concise alt text for informative images, make essential image information available as text, and avoid putting text in images. Spell out words instead of symbols when a screen reader may misread them.
- Format API identifiers and literal input as code spans. Format replaceable values as uppercase code spans, such as `API_TOKEN`, and identify them as placeholders; do not imply that readers should copy them unchanged.
- Use relevant, accurate examples to clarify tasks, edge cases, and unfamiliar behavior. Begin complex topics with a useful overview or example before deeper detail. State non-obvious requirements, show expected results, and test code examples against the documented API. Use transitions when they clarify how ideas connect.
- Use double quotation marks for ordinary quotations and single marks for quotations nested within them. Avoid italics for emphasis; use bold sparingly and never rely on bold alone to convey essential meaning.

### Comments and Maintenance

- Write source comments for intent, rationale, invariants, constraints, or non-obvious consequences that code does not express. Prefer clearer code or names over comments that narrate obvious operations.
- Public API documentation should explain the observable contract, use, relevant arguments and return values, restrictions, and gotchas. Review generated documentation for accuracy. Keep comments current when behavior changes.
- For public Rust APIs, document errors, panics, and safety requirements when applicable. Use the exact Rustdoc headings `# Errors`, `# Panics`, and `# Safety` as appropriate; explain caller invariants for unsafe functions. Do not catalog every conceivable panic from caller-supplied logic.
- In review comments, identify the wording or reader problem and suggest a concrete alternative when possible. Distinguish feedback on proposed text from source comments shipped with the software. Review and update relevant documentation when software changes; remove stale material or mark retained historical context clearly.

## Companion Documents

| Document | Description |
| --- | --- |