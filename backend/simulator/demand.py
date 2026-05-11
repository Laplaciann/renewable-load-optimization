from dataclasses import dataclass
import numpy as np
import pandas as pd


@dataclass
class DemandConfig:
    base_load_mw: float = 120
    residential_peak: float = 40
    industrial_load: float = 50
    commercial_peak: float = 30
    noise_std: float = 5
    seed: int = 42


class DemandModel:
    def __init__(self, config: DemandConfig):
        self.config = config
        np.random.seed(config.seed)

    def generate(self, time_index) -> pd.Series:
        hour = time_index.hour.values

        # residential:
        # morning + evening peaks
        residential = (
            self.config.residential_peak
            * (
                np.exp(-((hour - 8) ** 2) / 8)
                + 1.2 * np.exp(-((hour - 19) ** 2) / 10)
            )
        )

        # industrial:
        # daytime heavy
        industrial = np.where(
            (hour >= 7) & (hour <= 19),
            self.config.industrial_load,
            0.5 * self.config.industrial_load,
        )

        # commercial:
        # office hours
        commercial = (
            self.config.commercial_peak
            * np.exp(-((hour - 13) ** 2) / 18)
        )

        noise = np.random.normal(
            0,
            self.config.noise_std,
            len(time_index)
        )

        demand = (
            self.config.base_load_mw
            + residential
            + industrial
            + commercial
            + noise
        )

        demand = np.clip(demand, 0, None)

        return pd.Series(
            demand,
            index=time_index,
            name="demand"
        )
