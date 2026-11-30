<a id="section-tmp-usr">
</a>

# TMP-USR

This template provides the layout for user instructions.

Replace the prompts and examples with task-specific content. Keep each section; if a section has no applicable entries, state that none apply. Write for the intended users without assuming knowledge of the project's code or undocumented technical expertise. See [DES-008](../DES-008_User_Instructions_Document_Design.md) for the complete requirements.

<a id="section-purpose">
</a>

## Purpose

Summarize the task, when it is useful, and its intended users.

<a id="section-entry-condition">
</a>

<a id="section-entry-conditions">
</a>

## Entry Conditions

Describe the goal or problem that brings users to these instructions. Put prerequisites in Entry Resources.

<a id="section-exit-condition">
</a>

<a id="section-exit-conditions">
</a>

## Exit Conditions

Describe the observable user and software state after successful completion, including any intended partial result.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

| Type | Brief Description | Affected Step |
| --- | --- | --- |
| Warning | [PROCEDURE-WIDE HAZARD](#section-procedure-wide-warning) | Entire procedure |
| Caution | [STEP HAZARD](#section-step-caution) | Step 1 |

Replace the examples with all applicable warnings and cautions, including procedure-wide notices. Link each entry to its full notice in the Procedure. If none apply, state that none apply instead.

<a id="section-resources-to-collect-before-starting">
</a>

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |

List prerequisites and resources needed before starting, their purposes, where to find them, and the steps that use them. Explain how users can check that they are ready.

<a id="section-resources-to-keep-during-procedure">
</a>

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |

List resources collected during the procedure and retained for later use, their purposes, the steps that collect them, and the steps that use them.

<a id="section-procedure">
</a>

## Procedure

Replace the examples below with numbered actions and observable checks, including checks for the exit conditions. Identify controls and inputs by their actual labels. Explain unfamiliar terms and what users should see where needed; provide or link to guidance suitable for the same audience. Identify consequential, credible failures and their responses.

Place full notices before affected actions, including procedure-wide notices at the start of the Procedure. Give each notice a unique, stable link target immediately before it. If no notices apply, remove the example notices. Replace or remove the example recovery section according to the task's failure responses.

Add illustrations near relevant instructions when helpful. Provide useful alt text and essential information in text; do not rely on color or visual position alone. Keep illustrations accurate and screenshots free of private information.

<a id="section-procedure-wide-warning">
</a>

### Procedure-Wide Warning

**Warning:** Describe the hazard, consequence, and avoidance. State when to stop or seek help and whether recovery is possible. If recovery is possible, link directly to the applicable recovery steps.

<a id="section-step-caution">
</a>

### Step Caution

**Caution:** Describe the hazard, consequence, and avoidance for step 1. State when to stop or seek help and whether recovery is possible. If recovery is possible, follow [Step Recovery](#section-step-recovery).

1. Replace this example with the affected action and verification. If the check fails, follow [Step Recovery](#section-step-recovery).
2. Replace this example with the remaining normal steps and checks. On success, the procedure is complete; do not continue to Step Recovery.

<a id="section-step-recovery">
</a>

### Step Recovery

Replace this example with recovery steps, the state restored, required rechecks, and the precise point to resume or retry, or instructions to restart, stop, or seek help. Put recovery requiring more than 2 steps in its own USR document and link directly to its recovery steps from the notice. If recovery is not possible, say so and identify when and how to stop or seek help.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |