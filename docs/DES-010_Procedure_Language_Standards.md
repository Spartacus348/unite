<a id="section-des-010-procedure-language-standards">
</a>

# DES-010 Procedure Language Standards

This document defines language standards for contributors who write or review developer procedures.

<a id="section-design-status">
</a>

## Design Status

Implemented:

| Design Portion | Implementing Files |
| --- | --- |
| Actions and sequencing | A 2026-11-30 review checked OPS-001 through OPS-005 against these rules. OPS-001 ends its normal path explicitly before its recovery steps, as [TMP-OPS](templates/TMP-OPS.md) does. The review corrected a condition in OPS-001 that followed the list it governed, and overlapping cases in OPS-003 whose replacement design action was not named. It also corrected an OPS-003 caution that required a check after a step that could already edit. Steps that combine closely related actions remain, as P1 permits. |
| Complete procedures, checks, and notices | The same review found observable checks and cautions, with recovery steps where their hazards need them. It corrected OPS-004, whose verification named no command or expected result, by calling OPS-005. It also corrected an OPS-001 caution that said to stop when its recovery stops only in one case. |

<a id="section-purpose">
</a>

## Purpose

Operators need instructions that make actions, conditions, results, hazards, and responses unambiguous without requiring them to infer project-specific steps.

<a id="section-requirements">
</a>

## Requirements

This design covers developer procedures and their supporting notices and remediation. It supplements [DES-003 Language Standards](DES-003_Language_Standards.md), which remains authoritative for general prose, markup, and accessibility. It does not define the OPS document layout or automatically govern user instructions; [DES-008](DES-008_User_Instructions_Document_Design.md#section-design) explicitly applies the standards to user instructions.

1. Operators must be able to understand and perform actions with the information available to them, without inferring project-specific steps.
2. Operators must be able to distinguish the required order, conditions, and alternative paths through a procedure.
3. Operators must be able to recognize expected results, verify success, and respond to failures or unexpected results.
4. Operators must be aware of consequential hazards before affected actions and be able to find appropriate avoidance and response information.
5. Operators must be able to find and understand procedure information, including when visual cues or images are unavailable.
6. Instructions must preserve exact operational details and distinguish literal values from values operators must supply.

<a id="section-design">
</a>

## Design

The following rules apply the general language standards to procedural actions and notices. [DES-007](DES-007_Developer_Instructions_Document_Design.md#section-design) defines the developer instruction (OPS) layout, including the [index of warnings and cautions](DES-007_Developer_Instructions_Document_Design.md#section-warnings-and-cautions), and the required availability of [remediation](DES-007_Developer_Instructions_Document_Design.md#section-procedure). [REF-002](REF-002_Procedure_Language_Standards_Research.md) records the source research; it provides context, not project policy.

The Federal Aviation Administration (FAA) and National Aeronautics and Space Administration (NASA) Kennedy Space Center (KSC) sources [differ on notice placement](REF-002_Procedure_Language_Standards_Research.md#section-placement-conflict). This project chooses placement before the affected action so that the operator sees the hazard in time. FAA and NASA sentence-length targets are not additional limits; the review prompts in [DES-003](DES-003_Language_Standards.md#section-l3-keep-prose-concise-without-removing-needed-detail) apply. The sources address different operational contexts and are guidance, not automatically binding standards for this project.

<a id="section-p1-write-direct-complete-actions">
</a>

### P1. Write Direct, Complete Actions

Use imperative sentences and address the operator directly where useful. Focus each step on a single action where practical, and include or link to the information needed to perform it. Use the same terms for the same actions and objects. Preserve exact commands, identifiers, values, and interface labels. Identify replaceable placeholders. [Source 1](#section-source-1)

<a id="section-p2-make-sequence-and-conditions-explicit">
</a>

### P2. Make Sequence and Conditions Explicit

Number sequential actions in execution order. Put a condition before the action it controls, distinguish alternatives from sequential actions, and state when actions must be simultaneous, timed, or performed out of sequence. Minimize branching; when a branch or link is necessary, identify its destination and where to resume. Explicitly end the normal path or skip recovery when a recovery section follows it. Keep explanations separate from actions without separating information needed to perform them safely. [Source 2](#section-source-2)

<a id="section-p3-make-results-and-checks-observable">
</a>

### P3. Make Results and Checks Observable

State the expected indication or result after an action when needed to continue or verify success. Specify observable values, ranges, or tolerances when applicable. Describe what to do when a check fails or an unexpected result occurs, including when to stop or escalate. By default, if a check fails, the operator corrects the cause and repeats the check; state a response only when it differs from this default. Avoid requiring calculations when possible; provide a suitable calculation aid when needed. [Source 3](#section-source-3)

<a id="section-p4-write-notices-for-the-hazard">
</a>

### P4. Write Notices for the Hazard

Use a warning for possible injury or death and a caution for possible damage to systems, equipment, or data, including consequential security or service impacts. These software-related caution categories are project choices.

Label notices in text, not color alone. State the hazard, likely consequence, and specific avoidance information concisely. Place the full notice before the action or information it applies to. When notices occur together, order warnings before cautions and supplemental notes. [Source 4](#section-source-4)

State when to stop or escalate and whether recovery is possible. If no recovery is available, say so. A notice may summarize remediation guidance, but procedural recovery steps belong outside the notice, even if there are only 1 or 2. Link directly to those steps, not merely to a general document. State the restored state, required rechecks, and where to resume, retry, restart, stop, or escalate as applicable. [Source 5](#section-source-5)

<a id="section-p5-support-navigation-and-accessibility">
</a>

### P5. Support Navigation and Accessibility

Use clear, descriptive link text and headings. Link notice-index entries to unique targets immediately before their full notices, not to headings after the notices. Provide essential information in text rather than relying on images, color, or visual position alone. Keep explanations, lists, and links usable in source and rendered form. [Source 6](#section-source-6)

<a id="section-design-analysis">
</a>

## Design Analysis

Judgment about risk and appropriate detail can lead to inconsistent notices, actions, or checks. P1 asks for a single action per step only where practical and gives no test for when to split a step, so authors can divide similar steps differently. The project keeps closely related actions in one step, but has not recorded that choice as a rule.

Review of representative procedures with qualified operators is needed to evaluate their usability and safety. [DES-008](DES-008_User_Instructions_Document_Design.md#section-design) explicitly applies these standards to user instructions, but their suitability for that audience also needs evaluation.

The explicit end of the normal path and the default failure response in P3 were added because early drafts left the transition to recovery unclear and repeated the obvious failure response in each check.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-003 Language Standards](DES-003_Language_Standards.md) | Defines the general language and accessibility standards. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines OPS document structure and scope. |
| [REF-002 Procedure Language Standards Research](REF-002_Procedure_Language_Standards_Research.md) | Records findings and citations for procedure language guidance. |
| [FAA Human Factors Design Standard, Chapter 15](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) | Provides Human Factors Design Standard (HFDS) guidance on user documentation and procedures. |
| [NASA KSC Technical Documentation Style Guide](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf) | Provides guidance on technical documentation and procedures. |

<a id="section-sources">
</a>

## Sources

<a id="section-source-1">
</a>

### Source 1

[FAA Human Factors Design Standard, Chapter 15](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf), §§15.5.1.4.1–15.5.1.4.4; [NASA KSC Technical Documentation Style Guide](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf), §§3.11.2.2, 3.21.2. Placeholder formatting follows [DES-003 L7](DES-003_Language_Standards.md#section-l7-make-prose-and-markup-accessible).

<a id="section-source-2">
</a>

### Source 2

[FAA HFDS](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) §§15.5.1.3.2–15.5.1.3.3, 15.5.1.4.5, 15.5.1.5–15.5.1.6.3; [NASA KSC](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf) §§3.11.2.2, 3.21.2.

<a id="section-source-3">
</a>

### Source 3

[FAA HFDS](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) §§15.5.1.4.3, 15.5.1.4.6–15.5.1.4.8, 15.5.1.6.4. Failure response and escalation are project choices.

<a id="section-source-4">
</a>

### Source 4

[FAA HFDS](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) §§15.4.8.1–15.4.8.5, 15.5.1.1.4–15.5.1.1.5; [NASA KSC](https://standards.nasa.gov/sites/default/files/standards/KSC/F/0/ksc-df-107_rev_f_07082017.pdf) §3.20. FAA places notices before affected information; NASA KSC places them after the subject paragraph. This project chooses the former.

<a id="section-source-5">
</a>

### Source 5

[FAA HFDS](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) §15.4.8.6 excludes procedural steps from notices. Providing or linking to remediation, including stop, escalation, and recovery information, is a project choice.

<a id="section-source-6">
</a>

### Source 6

[FAA HFDS](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch15_User_documentation.pdf) §§15.6.1.2, 15.6.1.5–15.6.1.6, 15.6.2.3; [DES-003 L6](DES-003_Language_Standards.md#section-l6-structure-text-for-scanning-and-navigation), [L7](DES-003_Language_Standards.md#section-l7-make-prose-and-markup-accessible), and [L11](DES-003_Language_Standards.md#section-l11-keep-markdown-readable-as-source-and-when-rendered). Notice-link placement is a project choice.