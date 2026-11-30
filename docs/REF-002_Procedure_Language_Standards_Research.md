<a id="section-ref-002-procedure-language-standards-research">
</a>

# REF-002 Procedure Language Standards Research

This document summarizes Federal Aviation Administration (FAA) and National Aeronautics and Space Administration (NASA) research relevant to language in developer procedures and notices.

<a id="section-summary">
</a>

## Summary

The reviewed sources favor complete, consistent steps, explicit sequencing and conditions, observable results, and clear hazard notices. FAA and the NASA Kennedy Space Center (KSC) disagree about where notices belong: FAA places warnings and cautions before affected information, while KSC places notices after their subject paragraph. These sources address different contexts and do not themselves establish project requirements; [DES-010](DES-010_Procedure_Language_Standards.md) records the project's choices.

<a id="section-sources-and-applicability">
</a>

## Sources and Applicability

The [FAA Human Factors Design Standard (HFDS), Chapter 15](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf), is the 2003 chapter on user documentation, including operator and maintenance procedures. It incorporates criteria from earlier FAA, military, and other sources; its operational applicability and currency should be checked before using it as a governing standard. The [NASA Kennedy Space Center (KSC) Technical Documentation Style Guide, KSC-DF-107, Revision F](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf), dated July 8, 2017, addresses KSC technical documentation, including instructions for computer interfaces. NASA's [standards record](https://standards.nasa.gov/standard/KSC/KSC-DF-107) identifies it as not a NASA mandatory standard. The KSC PDF cover identifies Revision F, although its PDF metadata says Revision E.

The findings below are paraphrases unless quoted. Page numbers are printed page numbers. The existing instruction style research, reviewed 2026-11-29, also surveys FAA plain-language and NASA correspondence guidance; its local copies are outside the tracked documentation. Those sources and their institutional formatting rules are not automatically applicable to project procedures. Aviation and spaceflight guidance does not by itself define appropriate software-specific hazard classifications or guarantee that a procedure is usable or safe for its operators.

<a id="section-actions-and-terminology">
</a>

## Actions and Terminology

- FAA describes a procedure as instructions for one task, with supporting information and detail appropriate to the intended user; long or complex tasks can be divided into subtasks. Each step should contain the instructions and supporting information needed to complete it, and repeated actions or indications should use consistent wording ([HFDS §§15.5.1.1.1–15.5.1.1.3, 15.5.1.4.1–15.5.1.4.4, pp. 15-51, 15-53–15-54](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=55)).
- KSC calls for commands, execution-order presentation, and numbered lists for multistep computer operations. It follows the user's navigation path and distinguishes alternative methods from consecutive actions ([KSC §3.21.2, pp. 46–47](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf#page=56)).
- KSC generally shows interface feature names as they appear and identifies placeholders for user input, but its label rule also specifies exceptions for inconsistent capitalization, trailing punctuation, and shortcut underscores. Its prescribed typography is specific to its guide ([KSC §3.21.2.f–h, p. 47](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf#page=57)). Exact preservation of commands and identifiers and the project's placeholder conventions are project language choices, not a verbatim KSC rule; see [DES-003](DES-003_Language_Standards.md#section-l7-make-prose-and-markup-accessible) and [DES-010 P1](DES-010_Procedure_Language_Standards.md#section-p1-write-direct-complete-actions).

<a id="section-sequence-conditions-and-checks">
</a>

## Sequence, Conditions, and Checks

- FAA calls for numbered steps and places the condition before the action in conditional steps. It minimizes branching and cross-references, and requires explicit destinations and the information needed to return. Simultaneous actions or indications belong in the same step; nonsequential or timed work must make clear when it is performed ([HFDS §§15.5.1.3.2–15.5.1.3.3, 15.5.1.4.5, 15.5.1.5–15.5.1.6.3, pp. 15-53–15-55](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=57)).
- KSC separates explanations and notes from instructional steps ([KSC §3.21.2.d, p. 47](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf#page=57)). [DES-010 P2](DES-010_Procedure_Language_Standards.md#section-p2-make-sequence-and-conditions-explicit) applies this principle without separating information needed for safe execution.
- Where appropriate, FAA follows an action with an expected indication and applicable values or tolerances. It recommends precision no greater than the indicator can show, gives ranges as lower and upper values, and avoids calculations where possible or provides an aid when needed. Verification steps should use an appropriate, consistent format ([HFDS §§15.5.1.4.3, 15.5.1.4.6–15.5.1.4.8, 15.5.1.6.4, pp. 15-54–15-55](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=58)). [DES-010 P3](DES-010_Procedure_Language_Standards.md#section-p3-make-results-and-checks-observable)'s failure response, stop, and escalation expectations are project choices, not claims that these cited clauses prescribe them.

<a id="section-warnings-cautions-and-notes">
</a>

## Warnings, Cautions, and Notes

FAA defines a warning for possible injury or loss of life, a caution for possible damage to or destruction of equipment or systems, and a note for attention or additional information. For warnings and cautions, it specifies a brief hazard description, likely consequence, and specific avoidance information. When types are combined, their order is warning, caution, then note ([HFDS §§15.4.8.1–15.4.8.5, pp. 15-43–15-44](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=47)). KSC similarly distinguishes injury or death, equipment damage, and supplemental information; it calls for concise but complete notices and the same ordering ([KSC §3.20, pp. 45–46](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf#page=55)).

FAA requires specific steps to avoid a hazard in warnings and cautions (§§15.4.8.2–15.4.8.3), yet separately says notices must not contain procedural steps (§15.4.8.6). Both statements are relevant: avoidance information should not be confused with placing the procedure itself in a notice. [DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard)'s remediation links, stop or escalation guidance, and recovery information are project choices rather than requirements established by those FAA clauses.

<a id="section-placement-conflict">
</a>

### Placement Conflict

FAA states that warnings and cautions precede the information to which they apply; a note may immediately precede or follow depending on its content ([HFDS §§15.4.8.2–15.4.8.4, p. 15-43](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=47)). KSC instead places the title and statement of a warning, caution, or note immediately after the subject paragraph and keeps them on the same page ([KSC §3.20.a–b, p. 45](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf#page=55)). This is a genuine difference in document conventions, not a shared rule.

The FAA states: “Warnings shall precede the information to which they apply.” KSC specifies placement “immediately after the paragraph to which they pertain—the subject paragraph.” These excerpts illustrate the conflict; the linked sections provide the full context and formatting rules.

[DES-010 P4](DES-010_Procedure_Language_Standards.md#section-p4-write-notices-for-the-hazard) chooses the before-action convention so operators can encounter a hazard before acting; its notice-link landing rule in [P5](DES-010_Procedure_Language_Standards.md#section-p5-support-navigation-and-accessibility) is also a project choice. DES-010 extends cautions to software-related data, security, and service impacts; the cited FAA and KSC definitions do not explicitly classify those impacts. The source-specific page layout and typography are not adopted merely by citing these guides.

<a id="section-accessibility-and-readability">
</a>

## Accessibility and Readability

FAA recommends text descriptions of graphics, coding that does not rely on color alone, and documentation in formats convertible to alternate formats. For cognitive accessibility it recommends clear step-by-step instructions, including numbered, bulleted, or checkable steps ([HFDS §§15.6.1.2, 15.6.1.5–15.6.1.6, 15.6.2.3, pp. 15-69–15-70](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf#page=73)). Project link and heading conventions are defined by [DES-003](DES-003_Language_Standards.md#section-l6-structure-text-for-scanning-and-navigation) and [DES-010](DES-010_Procedure_Language_Standards.md#section-p5-support-navigation-and-accessibility) rather than by these FAA clauses.

The instruction-style review reports different FAA and NASA sentence-length targets: FAA Order 1000.36A suggests sentences typically no longer than 20 words, while NASA NAII 1450.3 suggests an average of 20 words or fewer ([FAA §6.a.4, p. 2](https://www.faa.gov/documentLibrary/media/Order/FAA_Order1000.36A.pdf); [NASA §4.8, pp. 51–52](https://nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1450_3_.pdf)). These are source-specific writing guidance, not additional project limits; [DES-010](DES-010_Procedure_Language_Standards.md#section-design) defers to the review prompts in [DES-003](DES-003_Language_Standards.md#section-l3-keep-prose-concise-without-removing-needed-detail).

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-010 Procedure Language Standards](DES-010_Procedure_Language_Standards.md) | Defines the project procedure language rules informed by this research. |
| [DES-003 Language Standards](DES-003_Language_Standards.md) | Defines general project prose, markup, and accessibility rules. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the structure and scope of developer instructions. |

<a id="section-sources">
</a>

## Sources

| Source | Description |
| --- | --- |
| [FAA HFDS Chapter 15, User Documentation](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) | 2003 human-factors criteria for user documentation and procedures. |
| [NASA KSC-DF-107, Revision F](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf) | 2017 KSC technical documentation style guide; its [standards record](https://standards.nasa.gov/standard/KSC/KSC-DF-107) describes its status. |
| [FAA Writing Standards, Order 1000.36A](https://www.faa.gov/documentLibrary/media/Order/FAA_Order1000.36A.pdf) | FAA plain-language guidance, effective 2023-12-21. |
| [NASA Guidelines and Standards for NASA Letters and Memorandums, NAII 1450.3](https://nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1450_3_.pdf) | Correspondence guidance containing general writing advice, effective 2024-11-01 and updated 2025-06-24. |