"""Compare independent capacity scenarios against the same resource catalogue."""
from .optimise import allocate

def compare(resources, scenarios):
    return {name: allocate(resources, demand["cpu"], demand["memory_gib"], demand["budget"])
            for name, demand in scenarios.items()}
