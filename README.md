# astack

A quality-gated pipeline for trustworthy, understandable AI-generated code.

astack wraps coding agents (Claude Code, Codex, Gemini CLI, and others) in checks
they cannot skip. Quality comes from enforcement outside the agent, not from
instructions inside it.

## Pipeline (v0.1 design)

1. **Spec**: Spec Kit produces a spec, plan and tasks with acceptance criteria.
2. **Tests**: a separate agent writes failing tests from the acceptance criteria.
   The tests are then locked.
3. **Build**: Superpowers implements until the locked tests pass.
4. **Gates**: CI runs lint, types, tests, security scans and the lock check.
5. **Review**: a different model reviews the diff against the spec.
6. **PR**: a human approves. Nothing merges without review.

## Status

Early development. The first slice covers the gates and the protected-test lockfile.

## Protected tests

Agents cannot weaken the tests they are judged by.

```bash
astack lock tests/      # record hashes of the protected test files
astack verify           # fail if any protected test was edited or deleted
```

New test files are allowed. Edits to locked tests fail CI. If a locked test is
wrong, the agent files a **Test dispute** issue (template in `.github/ISSUE_TEMPLATE/`)
and a human fixes the test and re-locks it.

## Pull requests

Every PR uses the evidence template in `.github/pull_request_template.md`:
acceptance criteria are ticked only with real output attached.

## License

MIT
