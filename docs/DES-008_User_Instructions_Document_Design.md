<a id="section-des-008-user-instructions-document-design">
</a>

# DES-008 User Instructions Document Design

This document defines user instructions for contributors who write or review project documentation.

<a id="section-design-status">
</a>

## Design Status

Partially implemented:

| Design Portion | Implementing Files or Status |
| --- | --- |
| USR section layout | [TMP-USR](templates/TMP-USR.md) provides a partial skeleton, but does not yet include all required sections or use the section names in this design. |
| Complete procedures and hazard handling | No USR documents exist to assess against this design. |

<a id="section-purpose">
</a>

## Purpose

Users need guidance to reach a specific goal from a known starting point without needing expertise in the project's code.

<a id="section-requirements">
</a>

## Requirements

Scope: This design covers instructions for end users performing specific tasks with the software. It does not define the software's behavior or replace developer instructions for code-involved operations.

1. A user must be able to identify whether the instructions apply, what is needed to begin, and what successful completion looks like.
2. A user must be able to carry out the task without memorizing the procedure or relying on knowledge of the project's code or undocumented technical expertise.
3. Instructions must contain or point to the information and resources needed to perform and verify the task.
4. Users must be made aware of consequential, credible risks before affected actions and be able to find appropriate responses when a problem occurs.
5. Instructions must be understandable and accessible to their intended users, including when illustrations are unavailable.

<a id="section-design">
</a>

## Design

User instruction (USR) documents guide end users through a focused task, from a specified starting situation to an observable result. They identify their intended users and any task-specific knowledge they need. Unlike developer instruction (OPS) documents, they do not assume development experience, knowledge of the tool's implementation language, or familiarity with the project's internals. They explain unfamiliar terms and provide or link to beginner-appropriate guidance for prerequisites, controls, inputs, and actions. Links needed to complete the task lead to information suitable for the same audience.

The general standards in [DES-003](DES-003_Language_Standards.md) apply, except that USR documents do not assume developer expertise. The procedure and notice standards in [DES-010](DES-010_Procedure_Language_Standards.md) also apply to USR documents, with references to operators read as users. The instructions provide sufficient detail for users to apply those standards without developer expertise.

USR documents have the sections from Purpose through Procedure below, in order before the common Companion Documents section. A section remains present when it has no applicable entries and states that none apply.

<a id="section-purpose-2">
</a>

### Purpose

Purpose summarizes the task, when it is useful, and its intended users.

<a id="section-entry-conditions">
</a>

### Entry Conditions

Entry Conditions identifies the situation that brings the user to the instructions, such as a goal or problem. It helps users confirm that they have selected the correct instructions. Prerequisites for beginning, including access, software state, and environment, belong in [Entry Resources](#section-entry-resources) rather than in Entry Conditions.

<a id="section-exit-conditions">
</a>

### Exit Conditions

Exit Conditions describes the observable user and software state after successful completion, including any intended partial result. The [Procedure](#section-procedure) provides checks for these conditions; an unsuccessful or incomplete run does not satisfy them by default.

<a id="section-warnings-and-cautions">
</a>

### Warnings and Cautions

This section indexes warnings and cautions near the beginning of the document; it does not replace notices in the Procedure. Each entry identifies the notice type, briefly describes the hazard, identifies the affected step or procedure-wide scope, and links directly to the notice. All applicable warnings and cautions appear in the index, including procedure-wide notices. If none apply, the section says so.

<a id="section-entry-resources">
</a>

### Entry Resources

This section lists resources and prerequisites needed before starting, their descriptions and purposes, where to find them, and the steps that use them. Entries may include accounts, permissions, required software state, environment, software versions, files, and other instructions. It explains how users can determine whether they are ready to begin.

<a id="section-collected-resources">
</a>

### Collected Resources

This section lists resources collected during the procedure and retained for later use. Each entry describes the resource and its purpose, the step that collects it, and the steps that use it.

<a id="section-procedure">
</a>

### Procedure

The Procedure takes the user from the [entry conditions](#section-entry-conditions) to the [exit conditions](#section-exit-conditions), with numbered actions, necessary information or links, and checks for success. It identifies consequential, credible failure modes and responses. Instructions identify controls and inputs by their actual labels, explain what the user should see where needed, and avoid requiring the user to infer missing steps.

Full warnings and cautions appear before affected actions, including at the start of the Procedure for procedure-wide hazards. Each notice has a unique, stable link target immediately before its text, so an index link does not skip past the notice. A descriptive heading can serve as the target.

Each notice states when to stop or seek help and whether recovery is possible, and provides or links to applicable remediation. Procedural recovery steps remain outside the notice, even when there are 2 or fewer; the notice links directly to those steps. A remediation procedure of 2 steps or fewer may be in the same document; one requiring more than 2 steps must be in its own USR document.

When recovery is possible, remediation identifies the state it restores, checks needed before continuing, and the exact disposition: where to resume or retry, whether to restart, or whether to stop or seek help. If recovery is not possible, the response states this and identifies when and how to stop or seek help. A failed check directs the user to its response rather than allowing an assumed continuation.

<a id="section-illustrations">
</a>

### Illustrations

Illustrations are encouraged when they help users locate controls, understand a sequence, or recognize an expected result. They appear near the relevant instructions, remain accurate as the software changes, and do not expose private information in screenshots. Illustrations supplement rather than replace the instructions: they have useful alt text, essential information is also provided in text, and the instructions do not rely on color or visual position alone.

<a id="section-design-analysis">
</a>

## Design Analysis

The layout and level of detail need review with intended users performing real tasks. The need for illustrations and the threshold for documenting a risk require judgment; a template alone cannot establish that instructions are usable, accurate, or safe. Review should include tasks without illustrations and failed checks requiring recovery.

The 2-step boundary for separate remediation may fragment recovery and make it harder for users to find where to resume. DES-010 was written for developer procedures and is explicitly applied here to user instructions; whether its language and notice rules need further adaptation for users requires evaluation.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-001 Documentation Design](DES-001_Documentation_Design.md) | Describes the role and intended audience of user instructions. |
| [DES-007 Developer Instructions Document Design](DES-007_Developer_Instructions_Document_Design.md) | Defines the related OPS layout and hazard handling. |
| [DES-010 Procedure Language Standards](DES-010_Procedure_Language_Standards.md) | Defines procedure and notice language standards applied by this design. |
| [TMP-USR](templates/TMP-USR.md) | Provides the current partial USR skeleton. |