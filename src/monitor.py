"""Core health-check and SLA calculation utilities."""
from dataclasses import dataclass
from typing import Dict, Iterable, List
from src.config import ServiceTarget


@dataclass(frozen=True)
class CheckResult:
    """Result of a single service health check."""

    service_name: str
    status_code: int
    latency_ms: float

    @property
    def is_healthy(self) -> bool:
        """Return True if HTTP status code indicates a healthy response."""
        return 200 <= self.status_code < 300


def evaluate_sla(results: Iterable[CheckResult]) -> float:
    """Calculate availability percentage (0.0 to 100.0) across check results."""
    items: List[CheckResult] = list(results)
    if not items:
        return 100.0
    healthy_count = sum(1 for item in items if item.is_healthy)
    return round((healthy_count / len(items)) * 100.0, 2)


def calculate_latency_stats(results: Iterable[CheckResult]) -> Dict[str, float]:
    """Return min, avg, and max latency in milliseconds across check results."""
    latencies = [item.latency_ms for item in results]
    if not latencies:
        return {"min_ms": 0.0, "avg_ms": 0.0, "max_ms": 0.0}
    return {
        "min_ms": round(min(latencies), 2),
        "avg_ms": round(sum(latencies) / len(latencies), 2),
        "max_ms": round(max(latencies), 2),
    }


def format_report(targets: Iterable[ServiceTarget], results: Iterable[CheckResult]) -> str:
    """Build a human-readable status summary for monitored targets."""
    result_map = {res.service_name: res for res in results}
    lines = ["Service Health Summary:"]
    for target in targets:
        res = result_map.get(target.name)
        if res is None:
            lines.append(f"- {target.name} ({target.url}): UNKNOWN")
        else:
            state = "UP" if res.is_healthy else "DOWN"
            lines.append(
                f"- {target.name} ({target.url}): {state} "
                f"[HTTP {res.status_code}, {res.latency_ms:.1f} ms]"
            )
    return "\n".join(lines)
