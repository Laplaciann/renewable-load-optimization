from backend.simulator.weather import WeatherConfig, WeatherGenerator
from backend.simulator.solar import SolarConfig, SolarPlant
from backend.simulator.wind import WindConfig, WindFarm
from backend.simulator.demand import DemandConfig, DemandModel

from backend.models.battery import BatteryConfig, Battery
from backend.engine.rule_based_dispatch import RuleBasedDispatcher

import pandas as pd
import matplotlib.pyplot as plt


weather = WeatherGenerator(
    WeatherConfig(days=3)
).generate()

solar = SolarPlant(
    SolarConfig(capacity_mw=250)
).generate(weather)

wind = WindFarm(
    WindConfig(capacity_mw=150)
).generate(weather)

demand = DemandModel(
    DemandConfig()
).generate(weather.index)

df = pd.DataFrame({
    "solar": solar,
    "wind": wind,
    "demand": demand
})

df["renewable"] = df["solar"] + df["wind"]
df["net_balance"] = df["renewable"] - df["demand"]

battery = Battery(
    BatteryConfig(
        capacity_mwh=300,
        max_charge_mw=80,
        max_discharge_mw=80,
        initial_soc=100
    )
)

dispatcher = RuleBasedDispatcher(battery)

results = dispatcher.run(df)

print(results.head(20))

fig, axes = plt.subplots(
    4,
    1,
    figsize=(14, 12),
    sharex=True
)

axes[0].plot(results.index, results["renewable"], label="Renewable")
axes[0].plot(results.index, results["demand"], label="Demand")
axes[0].legend()

axes[1].plot(results.index, results["battery_soc"], label="Battery SOC")
axes[1].legend()

axes[2].plot(results.index, results["battery_charge"], label="Charge")
axes[2].plot(results.index, results["battery_discharge"], label="Discharge")
axes[2].legend()

axes[3].plot(results.index, results["grid_import"], label="Grid Import")
axes[3].plot(results.index, results["curtailment"], label="Curtailment")
axes[3].legend()

plt.tight_layout()
plt.show()
