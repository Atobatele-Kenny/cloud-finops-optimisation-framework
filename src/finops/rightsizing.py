"""Screen resources for review, not automatic downsizing."""
import math

def review(cpu_p95, memory_p95, samples, minimum_samples=168, threshold=30):
    if not all(math.isfinite(x) and 0 <= x <= 100 for x in (cpu_p95, memory_p95, threshold)):
        raise ValueError("Utilisation must be a percentage")
    if samples < minimum_samples:
        return "insufficient_evidence"
    if cpu_p95 < threshold and memory_p95 < threshold:
        return "review_candidate"
    return "retain_for_now"
