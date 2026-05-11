from backend.simulator.weather import WeatherConfig, WeatherGenerator
from backend.simulator.solar import SolarConfig, SolarPlant
from backend.simulator.wind import WindConfig, WindFarm
from backend.simulator.demand import DemandConfig, DemandModel

import pandas as pd
import matplotlib.pyplot as plt


# 1) weather
weather = WeatherGenerator(
    WeatherConfig(days=3)
).generate()


# 2) generation
solar = SolarPlant(
    SolarConfig(capacity_mw=250)
).generate(weather)

wind = WindFarm(
    WindConfig(capacity_mw=150)
).generate(weather)


# 3) demand
demand = DemandModel(
    DemandConfig()
).generate(weather.index)


# 4) combine
df = pd.DataFrame(
    {
        "solar": solar,
        "wind": wind,
        "demand": demand,
    }
)

df["renewable"] = df["solar"] + df["wind"]
df["net_balance"] = df["renewable"] - df["demand"]


print(df.head(30))
print("\nSummary:\n")
print(df.describe())


# plotting
fig, axes = plt.subplots(
    3,
    1,
    figsize=(14, 10),
    sharex=True
)

axes[0].plot(df.index, df["solar"], label="Solar")
axes[0].plot(df.index, df["wind"], label="Wind")
axes[0].plot(df.index, df["renewable"], label="Total Renewable")
axes[0].legend()
axes[0].set_title("Generation")


axes[1].plot(df.index, df["demand"], label="Demand")
axes[1].legend()
axes[1].set_title("Demand")


axes[2].plot(df.index, df["net_balance"], label="Net Balance")
axes[2].axhline(0, linestyle="--")
axes[2].legend()
axes[2].set_title("Renewable - Demand")

plt.tight_layout()
plt.show()
