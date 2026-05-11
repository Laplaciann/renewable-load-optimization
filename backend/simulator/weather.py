from dataclasses import dataclass
import numpy as np
import pandas as pd


@dataclass
class WeatherConfig:
    days: int = 7
    seed: int = 42
    peak_irradiance: float = 1000.0
    avg_temp: float = 28.0
    temp_amplitude: float = 8.0
    avg_wind_scale: float = 8.0


class WeatherGenerator:
    def __init__(self, config: WeatherConfig):
        self.config = config
        np.random.seed(config.seed)

    def generate(self) -> pd.DataFrame:
        hours = self.config.days * 24

        time_index = pd.date_range(
            start="2026-01-01",
            periods=hours,
            freq="h"
        )

        hour_of_day = time_index.hour.values

        # solar irradiance
        daylight = (hour_of_day >= 6) & (hour_of_day <= 18)
        solar_phase = (hour_of_day - 6) / 12 * np.pi

        irradiance = np.where(
            daylight,
            self.config.peak_irradiance * np.sin(solar_phase),
            0
        )

        cloud_noise = np.random.uniform(
            0.7,
            1.0,
            size=hours
        )

        irradiance *= cloud_noise

        # temperature
        temperature = (
            self.config.avg_temp
            + self.config.temp_amplitude
            * np.sin(2 * np.pi * hour_of_day / 24)
            + np.random.normal(0, 1.5, hours)
        )

        # wind
        wind_speed = (
            np.random.weibull(2, hours)
            * self.config.avg_wind_scale
        )

        return pd.DataFrame(
            {
                "irradiance": irradiance,
                "temperature": temperature,
                "wind_speed": wind_speed,
            },
            index=time_index,
        )
