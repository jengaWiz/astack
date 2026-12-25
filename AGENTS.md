# astack: instructions for coding agents

astack is a quality-gated pipeline for trustworthy, understandable AI-generated code.
Quality comes from enforcement outside the agent (CI, locks, separate reviewers), not
from instructions inside it. Python only for now.

## Pipeline design

1. **Spec**: GitHub Spec Kit produces constitution, spec, plan and tasks with acceptance criteria.
2. **Tests**: a test-writer agent writes failing tests from the acceptance criteria; they are locked. (built: `astack write-tests`)
3. **Build**: the builder (Superpowers workflow) implements until the locked tests pass. (built: `astack build`)
4. **Gates**: CI runs ruff, pyright strict, pytest, pip-audit, Semgrep, Gitleaks, `astack verify`. (built)
5. **Review**: a different agent reviews the diff against the spec. (built: `astack review`)
6. **PR**: evidence template; a human approves every merge. (template built)

`astack run` chains stages 2, 3 and 5 end-to-end, committing between each stage.

Spec Kit and Superpowers are used as dependencies, never forked or edited.

## Hard rules

- Never edit or delete a file listed in `.astack/tests.lock`. If a locked test is wrong,
  file a Test dispute issue (`.github/ISSUE_TEMPLATE/test-dispute.md`) and stop.
- Never run `astack lock` to re-lock tests you changed. Only the maintainer re-locks.
- Never push to `main` directly for feature work; open a PR. No autonomous merges.
- Commits and PRs carry no AI co-author or credit lines (no `Co-Authored-By: Claude` etc.).
- The test writer and reviewer must be different agents from the builder (enforced in config).
- Agents run headlessly; the prompt is always passed as one argv entry, never through a shell.

## Layout

- `src/astack/lockfile.py`: protected-test lock (`lock`, `verify`, `add_to_lock`).
- `src/astack/config.py`: roles and agent commands; optional `astack.toml` overrides.
- `src/astack/agents.py`: headless agent runner.
- `src/astack/write_tests.py`: stage 2 and its enforced guarantees.
- `src/astack/build.py`: stage 3 and its enforced guarantees.
- `src/astack/review.py`: stage 5 and its enforced guarantees.
- `src/astack/run.py`: end-to-end orchestrator.
- `src/astack/mutate.py`: mutation testing gate wrapping mutmut.
- `src/astack/benchmark.py`: benchmark runner comparing plain-agent vs astack pipeline.
- `benchmarks/tasks/`: 6 coding tasks with specs and hidden tests for shadowdiff.
- `src/astack/cli.py`: `astack lock | verify | write-tests | build | review | run | mutate | benchmark`.
- `.github/workflows/gates.yml`: CI gates. `.github/CODEOWNERS`: maintainer-owned paths.

## Commands

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
ruff check . && ruff format --check .
pyright
pytest -q
astack verify
astack run specs/my-feature.md   # full pipeline: write-tests → build → review
astack mutate                    # mutation testing gate (requires mutmut)
astack benchmark <repo-url>     # compare plain-agent vs astack on benchmark tasks
```

All of these must pass before a commit.

## Conventions

- Strict typing (pyright strict). No `Any` leaks; narrow with `isinstance` plus `cast`.
- Every guarantee a stage claims must be enforced in code and covered by a test,
  including the failure path.
- Expected errors subclass `astack.errors.AstackError`; the CLI turns them into exit code 2.
- Keep slices small: one stage at a time, tested, committed, then pushed.
