from backend.simulator.demand import DemandConfig, DemandModel
import pandas as pd

time_index = pd.date_range(
    "2026-01-01",
    periods=72,
    freq="h"
)

demand = DemandModel(
    DemandConfig()
).generate(time_index)

print(demand.head(30))
print(demand.describe())
