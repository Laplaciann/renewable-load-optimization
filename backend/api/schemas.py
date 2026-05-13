from pydantic import BaseModel
from typing import List, Dict

class SimulationRequest(BaseModel):

    days: int = 3

    solar_capacity_mw: float = 250

    wind_capacity_mw: float = 150

    battery_capacity_mwh: float = 300

    battery_charge_mw: float = 80

    battery_discharge_mw: float = 80

    compute_max_mw: float = 100


class SimulationResponse(BaseModel):

    total_compute_energy: float

    total_grid_import: float

    final_battery_soc: float

    average_price: float

    timeseries: List[Dict]
