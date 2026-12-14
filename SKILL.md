---
name: review-typecheck-suppressions
description: Review a TypeScript patch when the type check turns green unexpectedly, or when a patch adds suppression directives or edits compiler scope. Distinguish a real code fix from silenced diagnostics. Not a general linting or test-running skill.
---

# Review TypeScript suppressions

1. Identify the candidate's actual base and the package or compiler project affected. Review staged and unstaged edits separately if both exist. Do not treat a clean index as a clean worktree; inspect new, untracked source files separately.
2. Run the supplied read-only scanner on the relevant zero-context diff (see README). Review every reported line in the new file. It flags standalone and trailing comment-shaped text, including lookalikes inside strings or templates. A candidate is not proof that TypeScript honored the directive; confirm it using the project compiler. It does not detect casts, weakening compiler settings, or diagnostics removed through file exclusions.
3. Inspect changes to tsconfig files (including inherited configs), package typecheck scripts, and CI separately. Compare the chosen project's effective options and input files on base and candidate using the project's existing compiler and equivalent environments. A missing entry point or a changed compiler version can explain a green result.
4. Reject new blanket suppression as proof of a fix. For valid negative type tests, use a narrow, explained expect-error and ensure the fixture is included by the real typecheck. If using it to assert a specific diagnostic, validate the diagnostic without the directive in an isolated fixture; the directive alone does not identify an error code.
5. Run the project's real check against the candidate and report the exact scope, any justified exceptions, and what was not checked. Never remove a pre-existing directive or weaken type checking outside the requested task.
