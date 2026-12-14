from ops_slo_burnrate import alert_windows, burn_rate, error_budget
from ops_slo_burnrate.cli import main


def test_budget_math():
    budget = error_budget(10000, 9990, target=0.999)
    assert budget["bad"] == 10
    assert budget["allowed_bad"] == 10.0
    assert budget["budget_consumed_pct"] == 100.0


def test_burn_and_windows():
    assert burn_rate(10000, 9900, target=0.999) == 10.0
    windows = alert_windows(10000, 9900, 10000, 9900, target=0.999)
    assert windows["firing"] is True
    assert windows["alerts"][0]["name"] == "page-slow-burn"
    calm = alert_windows(10000, 9999, 10000, 9999, target=0.999)
    assert calm["firing"] is False


def test_cli(capsys):
    code = main(
        [
            "--total",
            "10000",
            "--good",
            "9900",
            "--short-total",
            "10000",
            "--short-good",
            "9900",
            "--json",
            "--fail-on-alert",
        ]
    )
    assert code == 1
    assert '"burn_rate": 10.0' in capsys.readouterr().out
