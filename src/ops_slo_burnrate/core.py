"""SLO error-budget and multi-window burn-rate alerting."""

from __future__ import annotations


def error_budget(total, good, target=0.999):
    if total <= 0:
        raise ValueError("total must be positive")
    allowed_bad = total * (1 - target)
    bad = total - good
    return {
        "target": target,
        "total": total,
        "bad": bad,
        "allowed_bad": round(allowed_bad, 4),
        "remaining": round(allowed_bad - bad, 4),
        "budget_consumed_pct": round(100 * bad / allowed_bad, 4) if allowed_bad else 0.0,
        "error_rate": round(bad / total, 6),
        "availability": round(good / total, 6),
    }


def burn_rate(total, good, target=0.999):
    if total <= 0:
        raise ValueError("total must be positive")
    observed_error = (total - good) / total
    allowed_error = 1 - target
    return round(observed_error / allowed_error, 4) if allowed_error else 0.0


def alert_windows(short_total, short_good, long_total, long_good, target=0.999):
    """Multi-window burn-rate alerts in the style of the Google SRE workbook."""
    short_burn = burn_rate(short_total, short_good, target)
    long_burn = burn_rate(long_total, long_good, target)
    alerts = []
    if short_burn >= 14.4 and long_burn >= 14.4:
        alerts.append({"name": "page-fast-burn", "severity": "page", "burn_rate": short_burn})
    if short_burn >= 6 and long_burn >= 6:
        alerts.append({"name": "page-slow-burn", "severity": "page", "burn_rate": short_burn})
    if short_burn >= 3 and long_burn >= 3:
        alerts.append({"name": "ticket-burn", "severity": "ticket", "burn_rate": short_burn})
    if short_burn >= 1 and long_burn >= 1:
        alerts.append({"name": "watch-burn", "severity": "ticket", "burn_rate": short_burn})
    return {
        "target": target,
        "short_burn": short_burn,
        "long_burn": long_burn,
        "alerts": alerts,
        "firing": bool(alerts),
    }


def time_to_exhaust(budget, burn, window_seconds=30 * 24 * 3600):
    if burn <= 0:
        return None
    fraction_left = (
        max(0.0, budget["remaining"] / budget["allowed_bad"]) if budget["allowed_bad"] else 0.0
    )
    return round((fraction_left / burn) * window_seconds / 3600, 2)
