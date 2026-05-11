import pandas as pd

from backend.models.battery import Battery


class RuleBasedDispatcher:
    def __init__(self, battery: Battery):
        self.battery = battery

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        results = df.copy()

        soc_history = []
        charge_history = []
        discharge_history = []
        grid_import_history = []
        curtailment_history = []

        for _, row in results.iterrows():

            net = row["net_balance"]

            charge = 0
            discharge = 0
            grid_import = 0
            curtailment = 0

            # surplus renewable
            if net > 0:

                available_charge_room = (
                    self.battery.config.capacity_mwh
                    - self.battery.get_soc()
                )

                charge = min(
                    net,
                    self.battery.config.max_charge_mw,
                    available_charge_room
                )

                self.battery.charge(charge)

                curtailment = max(net - charge, 0)

            # deficit
            else:

                deficit = abs(net)

                available_discharge = min(
                    self.battery.get_soc(),
                    self.battery.config.max_discharge_mw
                )

                discharge = min(
                    deficit,
                    available_discharge
                )

                self.battery.discharge(discharge)

                grid_import = max(
                    deficit - discharge,
                    0
                )

            soc_history.append(
                self.battery.get_soc()
            )

            charge_history.append(charge)

            discharge_history.append(discharge)

            grid_import_history.append(grid_import)

            curtailment_history.append(curtailment)

        results["battery_soc"] = soc_history
        results["battery_charge"] = charge_history
        results["battery_discharge"] = discharge_history
        results["grid_import"] = grid_import_history
        results["curtailment"] = curtailment_history

        return results
