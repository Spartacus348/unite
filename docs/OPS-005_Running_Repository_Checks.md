<a id="section-ops-005-running-repository-checks">
</a>

# OPS-005 Running Repository Checks

This procedure guides contributors through the checks that every repository change needs before review.

<a id="section-entry-conditions">
</a>

## Entry Conditions

Another procedure directs the operator to run the checks, or a change in the worktree needs verification before review.

<a id="section-exit-conditions">
</a>

## Exit Conditions

- Each check reports its expected result, or each failure that cannot be corrected is recorded with its impact.
- `git diff` and `git status --short` contain only intended changes, and changes others made before the change are intact.
- If another procedure called this one, the operator has returned to its calling step with the recorded results.

<a id="section-warnings-and-cautions">
</a>

## Warnings and Cautions

No warnings or cautions apply. The checks do not change files; correcting a failure follows the procedure that made the change.

<a id="section-entry-resources">
</a>

## Entry Resources

| Resource | Description | Steps Used | Where to Find |
| --- | --- | --- | --- |
| Git, Python 3, and a shell | Run the checks and review the changes. | 1, 2, 5 | Installed on the operator's system |
| Documentation check script | Checks Markdown files and local links. | 1 | `scripts/check_docs.py` |
| NAV package prerequisites | Run a package's validation search. | 3 | The package's `doc.md` |
| Project toolchain | Runs the project-specific checks. | 4 | [Project-Specific Checks](#section-project-specific-checks) |

<a id="section-collected-resources">
</a>

## Collected Resources

| Resource | Description | Step Collected | Steps Used |
| --- | --- | --- | --- |
| Check results | Checks run, and any failures that cannot be corrected with their impact. | 1–5 | 6 |

<a id="section-procedure">
</a>

## Procedure

Run commands from the repository root. `PACKAGE` is the current path of a NAV package directory, including a package in `docs/retired/`. If a check fails, correct the change by following the procedure that made it, then run the check again. If the failure cannot be corrected, record it and its impact, and continue with the remaining checks.

<a id="section-project-specific-checks">
</a>

### Project-Specific Checks

This repository defines no project-specific checks. An adopting project lists its checks, such as tests and linters, in this table and replaces this paragraph.

| Check | Command | Expected Result |
| --- | --- | --- |

1. Run `python3 scripts/check_docs.py docs`. Check that it reports `No issues found.`
2. Run `git diff --check`. Check that it reports nothing.
3. For each NAV package that the change added, edited, or retired, run the validation search in the Search Usage section of `PACKAGE/doc.md`. Check that it returns every entry and exits with status 0. If no NAV package changed, continue to step 4.
4. Run each check in [Project-Specific Checks](#section-project-specific-checks). Check that each gives its expected result. If the table has no rows, continue to step 5.
5. Review `git diff` and `git status --short`, including new files. Check that they contain only intended changes and that changes others made before the change are intact.
6. If another procedure called this one, return to its calling step with the check results. Otherwise, the procedure is complete.

<a id="section-companion-documents">
</a>

## Companion Documents

| Document | Description |
| --- | --- |
| [DES-009 NAV Package Script Interface](DES-009_NAV_Package_Script_Interface.md) | Defines the search script that the validation search runs. |
| [DES-012 Contribution and Maintenance Design](DES-012_Contribution_and_Maintenance_Design.md#section-shared-checks) | Defines the shared checks and the project-specific section. |
| [OPS-004 Contributing and Maintaining](OPS-004_Contributing_and_Maintaining.md) | Calls this procedure to verify a change. |
