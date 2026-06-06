# PR Sheriff Demo

This repository is a live, intentionally small demonstration of
[PR Sheriff](https://github.com/marketplace/actions/pr-sheriff).

It contains three example pull requests:

| Scenario | Expected result |
| --- | --- |
| Small change with tests | Low risk, policy passes |
| Large feature without tests | Policy fails and asks for tests |
| Database migration | Sensitive path and stricter path rule are reported |

Each pull request gets one updatable PR Sheriff comment, annotations, and a Job
Summary report. Browse the open pull requests to see the Action working.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Policy

The repository uses a deliberately strict `.pr-sheriff.json` so each scenario
is easy to understand. The migration directory has a path-specific rule that
requires tests for every change.
