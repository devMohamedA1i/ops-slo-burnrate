"""CLI for ops-slo-burnrate."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import alert_windows, burn_rate, error_budget


def build_parser():
    p = argparse.ArgumentParser(prog="ops-slo-burnrate", description="Compute SLO burn rates.")
    p.add_argument("--target", type=float, default=0.999, help="SLO target, e.g. 0.999")
    p.add_argument("--total", type=int, required=True)
    p.add_argument("--good", type=int, required=True)
    p.add_argument("--short-total", type=int)
    p.add_argument("--short-good", type=int)
    p.add_argument("--json", action="store_true")
    p.add_argument("--fail-on-alert", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        budget = error_budget(args.total, args.good, args.target)
        report = {"budget": budget, "burn_rate": burn_rate(args.total, args.good, args.target)}
        firing = False
        if args.short_total is not None and args.short_good is not None:
            windows = alert_windows(
                args.short_total, args.short_good, args.total, args.good, args.target
            )
            report["windows"] = windows
            firing = windows["firing"]
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(
                f"burn_rate={report['burn_rate']} consumed={budget['budget_consumed_pct']}% "
                f"remaining={budget['remaining']}"
            )
            if firing:
                for alert in report["windows"]["alerts"]:
                    print(f"ALERT {alert['severity']} {alert['name']} burn={alert['burn_rate']}")
        return 1 if args.fail_on_alert and firing else 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
