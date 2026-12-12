"""Unit tests for DevOps Service Monitor."""
from src.config import DEFAULT_TARGETS
from src.monitor import (
    CheckResult,
    calculate_latency_stats,
    evaluate_sla,
    format_report,
)


def test_check_result_healthy():
    """Verify HTTP 2xx responses are treated as healthy."""
    ok_res = CheckResult(service_name="api-gateway", status_code=200, latency_ms=42.5)
    err_res = CheckResult(service_name="auth-service", status_code=503, latency_ms=120.0)
    assert ok_res.is_healthy is True
    assert err_res.is_healthy is False


def test_evaluate_sla():
    """Verify SLA percentage calculation."""
    results = [
        CheckResult("api-gateway", 200, 30.0),
        CheckResult("auth-service", 200, 45.0),
        CheckResult("redis-cache", 500, 15.0),
    ]
    assert evaluate_sla(results) == 66.67
    assert evaluate_sla([]) == 100.0


def test_format_report():
    """Verify human-readable report formatting."""
    results = [
        CheckResult("api-gateway", 200, 25.0),
        CheckResult("auth-service", 503, 99.0),
    ]
    report = format_report(DEFAULT_TARGETS, results)
    assert "api-gateway" in report and "UP" in report
    assert "auth-service" in report and "DOWN" in report
    assert "redis-cache" in report and "UNKNOWN" in report


def test_calculate_latency_stats():
    """Verify min, avg, and max latency calculation."""
    results = [
        CheckResult("api-gateway", 200, 20.0),
        CheckResult("auth-service", 200, 50.0),
        CheckResult("redis-cache", 200, 80.0),
    ]
    stats = calculate_latency_stats(results)
    assert stats == {"min_ms": 20.0, "avg_ms": 50.0, "max_ms": 80.0}
    assert calculate_latency_stats([]) == {"min_ms": 0.0, "avg_ms": 0.0, "max_ms": 0.0}
