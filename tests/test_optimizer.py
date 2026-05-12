from backend.simulator.weather import WeatherConfig, WeatherGenerator
from backend.simulator.solar import SolarConfig, SolarPlant
from backend.simulator.wind import WindConfig, WindFarm
from backend.simulator.demand import DemandConfig, DemandModel
from backend.simulator.pricing import( PricingConfig, ElectricityPriceSimulator,)

from backend.models.battery import BatteryConfig
from backend.models.compute_load import ComputeConfig

from backend.optimizer.dispatch_optimizer import DispatchOptimizer

import pandas as pd
import matplotlib.pyplot as plt


# weather
weather = WeatherGenerator(
    WeatherConfig(days=3)
).generate()

# generation
solar = SolarPlant(
    SolarConfig(capacity_mw=250)
).generate(weather)

wind = WindFarm(
    WindConfig(capacity_mw=150)
).generate(weather)

# demand
demand = DemandModel(
    DemandConfig()
).generate(weather.index)

#pricing
prices = ElectricityPriceSimulator(
    PricingConfig()
).generate(weather.index)

# dataframe
df = pd.DataFrame({
    "solar": solar,
    "wind": wind,
    "demand": demand,
    "price": prices
})

df["renewable"] = df["solar"] + df["wind"]


# optimizer
optimizer = DispatchOptimizer(

    df=df,

    battery_config=BatteryConfig(
        capacity_mwh=300,
        max_charge_mw=80,
        max_discharge_mw=80,
        initial_soc=100,
    ),

    compute_config=ComputeConfig(
        max_power_mw=100,
        revenue_per_mwh=120,
    ),

    grid_price_per_mwh=80,
)

optimizer.build()
optimizer.solve()

results = optimizer.results()

print(results.head(20))


# plots
fig, axes = plt.subplots(
    6,
    1,
    figsize=(14, 16),
    sharex=True
)

axes[0].plot(
    results.index,
    results["renewable"],
    label="Renewable"
)

axes[0].plot(
    results.index,
    results["demand"],
    label="Demand"
)

axes[0].legend()
axes[0].set_title("Renewable vs Demand")

axes[1].plot(
    results.index,
    results["price"],
    label="Electricity Price"
)

axes[1].legend()
axes[1].set_title("Dynamic Electricity Pricing")

axes[2].plot(
    results.index,
    results["optimized_compute"],
    label="Compute Load"
)

axes[2].legend()
axes[2].set_title("Renewable-Aware Compute Load")


axes[3].plot(
    results.index,
    results["optimized_soc"],
    label="Battery SOC"
)

axes[3].legend()
axes[3].set_title("Battery State of Charge")

axes[4].plot(
    results.index,
    results["optimized_charge"],
    label="Charge"
)

axes[4].plot(
    results.index,
    results["optimized_discharge"],
    label="Discharge"
)

axes[4].legend()
axes[4].set_title("Battery Dispatch")

axes[5].plot(
    results.index,
    results["optimized_grid_import"],
    label="Grid Import"
)

axes[5].legend()
axes[5].set_title("Grid Imports")

plt.tight_layout()
plt.show()
