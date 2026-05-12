from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class PricingConfig:

    base_price: float = 60

    peak_price: float = 150

    volatility: float = 10


class ElectricityPriceSimulator:

    def __init__(self, config: PricingConfig):
        self.config = config

    def generate(self, index):

        hours = index.hour

        prices = []

        for h in hours:

            # nighttime low prices
            if 0 <= h < 6:
                price = 50

            # morning ramp
            elif 6 <= h < 10:
                price = 90

            # solar-rich midday
            elif 10 <= h < 16:
                price = 40

            # evening peak
            elif 16 <= h < 22:
                price = 150

            # late evening
            else:
                price = 70

            prices.append(price)

        prices = np.array(prices, dtype=float)

        # add stochastic volatility
        noise = np.random.normal(
            0,
            self.config.volatility,
            len(prices)
        )

        prices += noise

        prices = np.clip(prices, 0, None)

        return pd.Series(
            prices,
            index=index,
            name="electricity_price"
        )
