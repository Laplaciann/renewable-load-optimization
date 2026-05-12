import pandas as pd
import pulp


class DispatchOptimizer:

    def __init__(
        self,
        df: pd.DataFrame,
        battery_config,
        compute_config,
        grid_price_per_mwh: float = 80,
    ):

        self.df = df
        self.battery_config = battery_config
        self.compute_config = compute_config
        self.grid_price = grid_price_per_mwh

        self.model = pulp.LpProblem(
            "RenewableDispatchOptimization",
            pulp.LpMaximize
        )

    def build(self):

        T = range(len(self.df))

        # =========================
        # VARIABLES
        # =========================

        self.compute = pulp.LpVariable.dicts(
            "compute",
            T,
            lowBound=self.compute_config.min_power_mw,
            upBound=self.compute_config.max_power_mw,
        )

        self.charge = pulp.LpVariable.dicts(
            "charge",
            T,
            lowBound=0,
            upBound=self.battery_config.max_charge_mw,
        )

        self.discharge = pulp.LpVariable.dicts(
            "discharge",
            T,
            lowBound=0,
            upBound=self.battery_config.max_discharge_mw,
        )

        self.grid_import = pulp.LpVariable.dicts(
            "grid_import",
            T,
            lowBound=0,
        )

        self.soc = pulp.LpVariable.dicts(
            "soc",
            T,
            lowBound=0,
            upBound=self.battery_config.capacity_mwh,
        )

        # =========================
        # BINARY VARIABLE
        # =========================

        self.battery_mode = pulp.LpVariable.dicts(
            "battery_mode",
            T,
            cat="Binary"
        )

        # =========================
        # OBJECTIVE
        # =========================

        self.model += pulp.lpSum(

            self.compute_config.revenue_per_mwh
            * self.compute[t]

            -

            self.grid_price
            * self.grid_import[t]

            for t in T
        )

        # =========================
        # CONSTRAINTS
        # =========================

        for t in T:

            renewable = self.df.iloc[t]["renewable"]
            demand = self.df.iloc[t]["demand"]

            # -------------------------
            # ENERGY BALANCE
            # -------------------------

            self.model += (

                renewable
                + self.grid_import[t]
                + self.discharge[t]

                ==

                demand
                + self.compute[t]
                + self.charge[t]

            )

	    # renewable-aware compute constraint
            self.model += (

                self.compute[t]

                <=
                renewable

            )

            # -------------------------
            # BATTERY DYNAMICS
            # -------------------------

            if t == 0:

                self.model += (

                    self.soc[t]

                    ==

                    self.battery_config.initial_soc

                    + (
                        self.battery_config.charge_efficiency
                        * self.charge[t]
                    )

                    - (

                        self.discharge[t]
                        /
                        self.battery_config.discharge_efficiency
                    )

                )

            else:

                self.model += (

                    self.soc[t]

                    ==

                    self.soc[t - 1]

                    + (
                        self.battery_config.charge_efficiency
                        * self.charge[t]
                    )

                    - (

                        self.discharge[t]
                        /
                        self.battery_config.discharge_efficiency
                    )

                )

            # -------------------------
            # MUTUALLY EXCLUSIVE
            # CHARGE / DISCHARGE
            # -------------------------

            self.model += (

                self.charge[t]

                <=

                self.battery_mode[t]
                * self.battery_config.max_charge_mw

            )

            self.model += (

                self.discharge[t]

                <=

                (
                    1
                    - self.battery_mode[t]
                )
                * self.battery_config.max_discharge_mw

            )

    def solve(self):

        self.model.solve()

    def results(self):

        output = self.df.copy()

        output["optimized_compute"] = [
            pulp.value(self.compute[t])
            for t in range(len(self.df))
        ]

        output["optimized_charge"] = [
            pulp.value(self.charge[t])
            for t in range(len(self.df))
        ]

        output["optimized_discharge"] = [
            pulp.value(self.discharge[t])
            for t in range(len(self.df))
        ]

        output["optimized_soc"] = [
            pulp.value(self.soc[t])
            for t in range(len(self.df))
        ]

        output["optimized_grid_import"] = [
            pulp.value(self.grid_import[t])
            for t in range(len(self.df))
        ]

        output["battery_mode"] = [
            pulp.value(self.battery_mode[t])
            for t in range(len(self.df))
        ]

        return output
