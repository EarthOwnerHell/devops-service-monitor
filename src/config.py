"""Configuration loader for DevOps Service Monitor."""
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ServiceTarget:
    """Represents a monitored HTTP service endpoint."""

    name: str
    url: str
    timeout_sec: float = 5.0


DEFAULT_TARGETS: List[ServiceTarget] = [
    ServiceTarget(name="api-gateway", url="https://api.example.local/health", timeout_sec=3.0),
    ServiceTarget(name="auth-service", url="https://auth.example.local/health", timeout_sec=3.0),
    ServiceTarget(name="redis-cache", url="https://cache.example.local/ping", timeout_sec=2.0),
]
