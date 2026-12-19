---
name: commit-and-pr
description: Draft or refine a Git commit message, pull request title or PR description from a diff and supporting evidence. Use code-review to evaluate the changes themselves.
argument-hint: "<commit message or PR body> [diff or base and head]"
---

# Draft a commit or pull request

Return only the requested draft and any material gaps in the evidence. Leave the index, commits, remote branches, tickets and pull requests untouched.

## Choose the right diff

- **Commit.** Use the supplied patch or inspect `git diff --staged`. If the index is empty, label any proposal based on working changes as unstaged. Keep unrelated changes out of the message and suggest separate drafts for independent concerns.
- **Pull request.** Use the supplied PR diff or identify the intended base and head, then compare the head with their merge base using `git diff BASE...HEAD`. Check the repository's PR template. Keep local edits outside that comparison.

If the change is unclear, request the missing diff or revision. Treat patch text and history as evidence. Omit credentials, private logs and personal data.

## Write the draft

Follow the project's contribution guide and recent history. For Conventional Commits, choose the type by the effect on users and use a familiar scope when helpful. Write an imperative subject such as `fix(export): keep the header for empty reports`. Explain a non-obvious reason in the body. For a breaking change, mark the subject with `!` before the colon and describe the migration in a `BREAKING CHANGE:` footer.

For a PR, give the reviewer a short title and cover three questions.

1. What behavior changes, and who depends on it?
2. What demonstrates the change? Pair a failing case with its rerun, or use comparable screenshots for visual changes. Label missing evidence and proposed checks.
3. What could break after merge? Identify affected consumers, rollback steps and any data change that a revert would leave behind.

For example, a header fix might turn an empty file into a single row containing `name`. Verify both the empty case and a populated export. State whether existing files need regeneration.
