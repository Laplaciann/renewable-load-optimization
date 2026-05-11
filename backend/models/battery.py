from dataclasses import dataclass


@dataclass
class BatteryConfig:
    capacity_mwh: float = 200
    max_charge_mw: float = 50
    max_discharge_mw: float = 50
    charge_efficiency: float = 0.95
    discharge_efficiency: float = 0.95
    initial_soc: float = 100


class Battery:
    def __init__(self, config: BatteryConfig):
        self.config = config
        self.soc = config.initial_soc

    def charge(self, power_mw: float, duration_hr: float = 1.0):
        power_mw = min(
            power_mw,
            self.config.max_charge_mw
        )

        energy_added = (
            power_mw
            * duration_hr
            * self.config.charge_efficiency
        )

        self.soc = min(
            self.soc + energy_added,
            self.config.capacity_mwh
        )

    def discharge(self, power_mw: float, duration_hr: float = 1.0):
        power_mw = min(
            power_mw,
            self.config.max_discharge_mw
        )

        energy_removed = (
            power_mw
            * duration_hr
            / self.config.discharge_efficiency
        )

        self.soc = max(
            self.soc - energy_removed,
            0
        )

    def get_soc(self):
        return self.soc
