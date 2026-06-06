# PR Sheriff Demo

This repository is a live, intentionally small demonstration of
[PR Sheriff](https://github.com/marketplace/actions/pr-sheriff).

It contains three open example pull requests:

| Scenario | Live PR | Result |
| --- | --- | --- |
| Small change with tests | [PR #1](https://github.com/Hayal08/pr-sheriff-demo/pull/1) | Low risk, policy passes |
| Large feature without tests | [PR #2](https://github.com/Hayal08/pr-sheriff-demo/pull/2) | Policy fails and asks for tests |
| Database migration | [PR #3](https://github.com/Hayal08/pr-sheriff-demo/pull/3) | Sensitive path and stricter path rule are reported |

Each pull request gets one updatable PR Sheriff comment, annotations, and a Job
Summary report. Browse the open pull requests to see the Action working.

## Live reports

### Small change with tests

[Open PR #1](https://github.com/Hayal08/pr-sheriff-demo/pull/1)

![PR Sheriff passes a small tested change](assets/safe-change-report.png)

### Large feature without tests

[Open PR #2](https://github.com/Hayal08/pr-sheriff-demo/pull/2)

![PR Sheriff requires tests for a large change](assets/missing-tests-report.png)

### Sensitive database migration

[Open PR #3](https://github.com/Hayal08/pr-sheriff-demo/pull/3)

![PR Sheriff reports a sensitive migration path rule](assets/migration-rule-report.png)

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Policy

The repository uses a deliberately strict `.pr-sheriff.json` so each scenario
is easy to understand. The migration directory has a path-specific rule that
requires tests for every change.
