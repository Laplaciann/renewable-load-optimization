from dataclasses import dataclass
import pandas as pd
import numpy as np


@dataclass
class SolarConfig:
    capacity_mw: float = 100
    efficiency: float = 0.20
    reference_temp: float = 25.0
    temp_coefficient: float = 0.004


class SolarPlant:
    def __init__(self, config: SolarConfig):
        self.config = config

    def generate(self, weather_df: pd.DataFrame) -> pd.Series:
        irradiance = weather_df["irradiance"]
        temperature = weather_df["temperature"]

        effective_efficiency = (
            self.config.efficiency
            * (
                1
                - self.config.temp_coefficient
                * (temperature - self.config.reference_temp)
            )
        )

        power = (
            self.config.capacity_mw
            * (irradiance / 1000)
            * effective_efficiency
            / self.config.efficiency
        )

        power = np.where(
            power<1e-6,
            0,power
        )

        return pd.Series(
            power,
            index=weather_df.index,
            name="solar_power",
        )
