from dataclasses import dataclass


@dataclass
class ComputeConfig:
    max_power_mw: float = 100
    min_power_mw: float = 0

    revenue_per_mwh: float = 120

    ramp_rate_mw: float = 40
