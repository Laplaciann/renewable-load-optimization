from dataclasses import dataclass
import pandas as pd
import numpy as np


@dataclass
class WindConfig:
    capacity_mw: float = 80
    cut_in_speed: float = 3.0
    rated_speed: float = 12.0
    cut_out_speed: float = 25.0


class WindFarm:
    def __init__(self, config: WindConfig):
        self.config = config

    def generate(self, weather_df: pd.DataFrame) -> pd.Series:
        v = weather_df["wind_speed"]

        power = np.zeros(len(v))

        ramp_mask = (
            (v >= self.config.cut_in_speed)
            & (v < self.config.rated_speed)
        )

        rated_mask = (
            (v >= self.config.rated_speed)
            & (v < self.config.cut_out_speed)
        )

        # cubic ramp
        power[ramp_mask] = (
            self.config.capacity_mw
            * (
                (
                    v[ramp_mask]
                    - self.config.cut_in_speed
                )
                /
                (
                    self.config.rated_speed
                    - self.config.cut_in_speed
                )
            ) ** 3
        )

        # full power
        power[rated_mask] = self.config.capacity_mw

        power = np.where(
            power<1e-6,
            0,
            power
        )

        return pd.Series(
            power,
            index=weather_df.index,
            name="wind_power"
        )
