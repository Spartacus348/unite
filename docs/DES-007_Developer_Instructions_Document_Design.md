<a id="section-des-007-developer-instructions-document-design">
</a>

# DES-007 Developer Instructions Document Design

This document defines developer instructions for contributors who write or review project documentation.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| OPS section layout | [TMP-OPS](templates/TMP-OPS.md) provides the section skeleton and resource and notice index tables. |
| Complete procedures and hazard handling | [OPS-001](OPS-001_Creating_a_Document.md) and [OPS-002](OPS-002_Editing_a_Document.md) are complete procedures with assessed hazards; [OPS-003](OPS-003_Retiring_a_Document.md) is an incomplete skeleton. The explicit normal path before recovery is present in OPS-001 and TMP-OPS. |

<a id="section-purpose">
</a>

## Purpose

Developers and other code-involved operators cannot be expected to memorize every interaction with the codebase. Procedures derived only from personal expertise can become inaccurate as the code changes and can allow errors to recur.

<a id="section-requirements">
</a>

## Requirements

Scope: This design covers instructions for developers and other code-involved operators performing project procedures. It does not replace user instructions, define the procedures themselves, or define the language standards within the instructions.

1. A qualified operator must be able to carry out the procedure without memorizing its precise steps or relying on undocumented project-specific knowledge.
2. Instructions must either contain or point to all information and resources required to execute them.
3. Operators must be made aware of consequential, credible failure modes and risks, and how to respond to them.
4. Operators must be able to find applicable notices before performing the affected actions and find remediation when needed.

<a id="section-design">
</a>

## Design

OPS documents provide instructions for developers and other code-involved operators. Each document addresses a focused task, starting from a specified situation and describing the resulting state. Procedure language follows [DES-010 Procedure Language Standards](DES-010_Procedure_Language_Standards.md) and the general standards in [DES-003](DES-003_Language_Standards.md).

OPS documents have the following sections in order before the common Companion Documents section. A section remains present when it has no applicable entries and states that none apply.

<a id="section-entry-conditions">
</a>

### Entry Conditions

Entry Conditions identifies the situation that brings the operator to the procedure, such as a need, event, or request. These conditions help operators confirm that they have selected the correct instructions. Prerequisites for beginning, including access, system state, and environment, belong in [Entry Resources](#section-entry-resources) rather than in Entry Conditions.

<a id="section-exit-conditions">
</a>

### Exit Conditions

Exit Conditions describes the observable operator and system state after successful completion, including any intended partial resolution. The [Procedure](#section-procedure) provides checks for these conditions; an unsuccessful or incomplete run does not satisfy them by default.

<a id="section-warnings-and-cautions">
</a>

### Warnings and Cautions

This section is an index near the beginning of the document, not a substitute for notices in the Procedure. Each entry identifies the notice type, briefly describes the hazard, identifies the affected step or task-wide scope, and links directly to the notice. Each applicable warning and caution appears in the index, including notices for risks that apply throughout the task. If there are none, the section explicitly says so.

<a id="section-entry-resources">
</a>

### Entry Resources

This section lists resources and prerequisites needed before starting, with their descriptions and purposes, where to find them, and the steps that use them. Relevant entries can include tools, permissions and access, required system state, environment, versions, and other documents. Operators use this section to determine whether they can begin.

<a id="section-collected-resources">
</a>

### Collected Resources

This section lists resources collected during the procedure and retained for later use. Each entry describes the resource and its purpose, the step that collects it, and the steps that use it.

<a id="section-procedure">
</a>

### Procedure

The Procedure takes the operator from the [entry conditions](#section-entry-conditions) to the [exit conditions](#section-exit-conditions), with the information or links needed for each action and applicable verification. It identifies consequential, credible failure modes and their responses. Full warnings and cautions appear before the affected actions, including at the start of the Procedure for task-wide hazards. Each notice has a unique, stable link target immediately before its text, so an index link does not skip past the notice. A descriptive heading can serve as the target.

Each notice states when to stop or escalate and whether recovery is possible, and provides or links to applicable remediation. A notice at the start of the Procedure applies to every step; a step repeats its stop or escalation guidance only when the step's response differs. Procedural recovery steps remain outside the notice, even when there are 2 or fewer; the notice links directly to those steps. A remediation procedure of 2 steps or fewer may be in the same document; one requiring more than 2 steps must be in its own OPS document. When recovery follows the normal steps in the same document, the normal path explicitly ends or skips recovery, and a failure directs the operator to it.

When recovery is possible, remediation identifies the state it restores, checks needed before continuing, and the exact disposition: where to resume or retry, whether to restart, or whether to stop or escalate. If recovery is not possible, the response states this and identifies when and how to stop or escalate. A failed check directs the operator to its response rather than allowing an assumed continuation. When a step states no response, the default response in [DES-010 P3](DES-010_Procedure_Language_Standards.md#section-p3-make-results-and-checks-observable) applies.

<a id="section-qualified-operator">
</a>

### Qualified Operator

A qualified operator can use Git, Markdown, and a shell, and can edit repository documents. The operator knows that [NAV-001](NAV-001_Table_Of_Contents.md) indexes project documents and has read [DES-001](DES-001_Documentation_Design.md). Procedures do not explain this knowledge; they provide the project-specific information beyond it. Procedures may still link to NAV-001 or other documents for convenience.

<a id="section-design-analysis">
</a>

## Design Analysis

Drafting OPS-002 exposed a need to distinguish normal completion from a following recovery section; the design now requires an explicit normal path and failure destination. The adequacy of the layout and the threshold for documenting a risk still require review with operators.

A review of the OPS-002 draft found repeated escalation guidance and explanations of Git usage. Without a defined operator baseline, authors explained anything an operator might not know. Without notice carryover or a default failure response, they repeated the same guidance in each step. The [qualified operator](#section-qualified-operator) baseline, notice carryover, and default failure response address these causes. The baseline has been checked with operators, and OPS-001 and OPS-002 were trimmed to it.

The 2-step boundary for placing remediation in a separate document may fragment recovery and make it harder to find where to resume. It does not specify how to count nested steps or how a separate procedure returns to its caller. Representative recovery tasks with intended operators could evaluate the boundary and the clarity of cross-document navigation.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Describes the role and intended audience of developer instructions. |
| [DES-010 Procedure Language Standards](DES-010_Procedure_Language_Standards.md) | Defines language standards for writing procedures and notices. |
| [TMP-OPS](templates/TMP-OPS.md) | Provides the OPS section and table skeleton. |