# ops-slo-burnrate

Error-budget and multi-window SLO burn-rate calculator outputting alert thresholds.
Written in Python for DevOps, observability, and release operations, it runs locally and its test suite is fully testable offline.

## Problem

Raw error counts hide remaining budget. Burn rate expresses error consumption speed relative to the SLO, enabling the standard multi-window paging rules.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Compute budget and burn:

```bash
ops-slo-burnrate --target 0.999 --total 100000 --good 99950
```

3. Evaluate multi-window alerts:

```bash
ops-slo-burnrate --total 100000 --good 99950 --short-total 10000 --short-good 9900 --json --fail-on-alert
```

## Architecture

Budget maths derives allowed errors from `1 - target`. Burn rate divides observed error rate by allowed error rate. Short/long window pairs feed page-fast (14.4x), page-slow (6x), ticket (3x), and watch (1x) thresholds. `time_to_exhaust` estimates hours until budget exhaustion at the current burn.

## Usage

```python
from ops_slo_burnrate import burn_rate, error_budget

print(burn_rate(10000, 9900), error_budget(10000, 9900)["remaining"])
```

CLI flags: `--target`, `--total`, `--good`, optional `--short-total`/`--short-good`, `--json`, and `--fail-on-alert`.

## License

Apache-2.0. See [LICENSE](LICENSE).
