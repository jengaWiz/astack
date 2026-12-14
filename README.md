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

Early development. Built so far: CI gates, the protected-test lockfile, and stage 2
(the test writer).

## Writing tests from a spec

```bash
astack write-tests specs/my-feature/spec.md
```

The test-writer agent reads the spec and adds new test files. astack then checks,
outside the agent, that:

- the working tree was clean before the agent ran;
- the agent only added `test_*.py` or `conftest.py` files under `tests/`;
- the new tests fail, because nothing is implemented yet;

and adds the new tests to the protected-test lock.

## Agents and roles

Agents run headlessly through their CLIs. Defaults:

| Role        | Agent  |
| ----------- | ------ |
| test_writer | codex  |
| builder     | claude |
| reviewer    | codex  |

The test writer and the reviewer must differ from the builder. Override roles or add
any CLI agent in `astack.toml`:

```toml
[roles]
test_writer = "gemini"

[agents.gemini]
command = ["gemini", "-p", "{prompt}"]
```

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
