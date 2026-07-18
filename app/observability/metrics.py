"""
Application metrics registry.
"""

from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter


@dataclass
class MetricCounter:
    """
    In-memory metric counter.
    """

    name: str
    description: str
    value: int = 0

    def increment(self) -> None:
        """
        Increment the counter.
        """

        self.value += 1


class MetricsRegistry:
    """
    Minimal Prometheus-compatible metrics registry.
    """

    def __init__(self) -> None:
        """
        Initialize process-local HTTP counters.
        """
        self.requests = MetricCounter("http_requests_total", "Total HTTP requests.")
        self.errors = MetricCounter("http_errors_total", "Total HTTP error responses.")

    def render_prometheus(self) -> str:
        """
        Render metrics in Prometheus text format.
        """

        return "\n".join(
            [
                f"# HELP {self.requests.name} {self.requests.description}",
                f"# TYPE {self.requests.name} counter",
                f"{self.requests.name} {self.requests.value}",
                f"# HELP {self.errors.name} {self.errors.description}",
                f"# TYPE {self.errors.name} counter",
                f"{self.errors.name} {self.errors.value}",
                "",
            ]
        )


metrics_registry = MetricsRegistry()


def now() -> float:
    """
    Return monotonic time.
    """

    return perf_counter()
