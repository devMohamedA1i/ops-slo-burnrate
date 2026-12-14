"""SLO burn-rate alerting."""

from .core import alert_windows, burn_rate, error_budget, time_to_exhaust

__version__ = "0.1.0"
__all__ = ["alert_windows", "burn_rate", "error_budget", "time_to_exhaust"]
