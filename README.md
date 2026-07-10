# Agent Memory Compaction Regression Tester

A small, dependency-light CLI for coding agents increasingly compress long sessions into memory summaries, but teams lack a quick way to detect when compaction drops decisions, files, risks, or TODOs.

## Pain point

Coding agents increasingly compress long sessions into memory summaries, but teams lack a quick way to detect when compaction drops decisions, files, risks, or TODOs.

## Why now

Agentic CLIs and long-running coding sessions are trending; reliable handoff memory is now a practical production concern.

## Install / run

```bash
python -m pip install -e .
python memory_compaction_tester.py --help
```

## Example

```bash
python memory_compaction_tester.py examples/session.txt
```

The command prints JSON similar to `examples/expected.json` and exits non-zero when it finds a blocking issue.

## Self-check

```bash
python -m pytest -q
```

## Roadmap

- Add SARIF output
- Support LLM-graded optional checks
- Track regressions across CI runs

## License

MIT
