# Agent Memory Compaction Regression Tester

一个轻量 CLI，用来解决：Coding agents increasingly compress long sessions into memory summaries, but teams lack a quick way to detect when compaction drops decisions, files, risks, or TODOs.

## 痛点

Coding agents increasingly compress long sessions into memory summaries, but teams lack a quick way to detect when compaction drops decisions, files, risks, or TODOs.

## 为什么现在值得做

Agentic CLIs and long-running coding sessions are trending; reliable handoff memory is now a practical production concern.

## 安装 / 运行

```bash
python -m pip install -e .
python memory_compaction_tester.py --help
```

## 示例

```bash
python memory_compaction_tester.py examples/session.txt
```

命令会输出 JSON 报告；发现阻塞问题时返回非零退出码，适合放进 CI。

## 自检

```bash
python -m pytest -q
```

## 路线图

- Add SARIF output
- Support LLM-graded optional checks
- Track regressions across CI runs

## 许可证

MIT
