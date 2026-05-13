import pandas as pd

from backend.simulator.weather import (
    WeatherConfig,
    WeatherGenerator,
)

from backend.simulator.solar import (
    SolarConfig,
    SolarPlant,
)

from backend.simulator.wind import (
    WindConfig,
    WindFarm,
)

from backend.simulator.demand import (
    DemandConfig,
    DemandModel,
)

from backend.simulator.pricing import (
    PricingConfig,
    ElectricityPriceSimulator,
)

from backend.models.battery import BatteryConfig

from backend.models.compute_load import ComputeConfig

from backend.optimizer.dispatch_optimizer import (
    DispatchOptimizer,
)

from backend.database.db import SessionLocal

from backend.database.models import SimulationRun

def run_simulation(request):

    # =====================================
    # WEATHER
    # =====================================

    weather = WeatherGenerator(
        WeatherConfig(days=request.days)
    ).generate()

    # =====================================
    # GENERATION
    # =====================================

    solar = SolarPlant(
        SolarConfig(
            capacity_mw=request.solar_capacity_mw
        )
    ).generate(weather)

    wind = WindFarm(
        WindConfig(
            capacity_mw=request.wind_capacity_mw
        )
    ).generate(weather)

    # =====================================
    # DEMAND
    # =====================================

    demand = DemandModel(
        DemandConfig()
    ).generate(weather.index)

    # =====================================
    # PRICING
    # =====================================

    prices = ElectricityPriceSimulator(
        PricingConfig()
    ).generate(weather.index)

    # =====================================
    # DATAFRAME
    # =====================================

    df = pd.DataFrame({

        "solar": solar,

        "wind": wind,

        "demand": demand,

        "price": prices,

    })

    df["renewable"] = (
        df["solar"]
        + df["wind"]
    )

    # =====================================
    # OPTIMIZER
    # =====================================

    optimizer = DispatchOptimizer(

        df=df,

        battery_config=BatteryConfig(

            capacity_mwh=request.battery_capacity_mwh,

            max_charge_mw=request.battery_charge_mw,

            max_discharge_mw=request.battery_discharge_mw,

            initial_soc=100,
        ),

        compute_config=ComputeConfig(

            max_power_mw=request.compute_max_mw,

            revenue_per_mwh=120,
        ),
    )

    optimizer.build()

    optimizer.solve()

    results = optimizer.results()

    # =====================================
    # SAVE TO DATABASE
    # =====================================

    db = SessionLocal()

    simulation = SimulationRun(

        total_compute_energy=float(
            results["optimized_compute"].sum()
        ),

        total_grid_import=float(
            results["optimized_grid_import"].sum()
        ),

        final_battery_soc=float(
            results["optimized_soc"].iloc[-1]
        ),

        average_price=float(
            results["price"].mean()
        ),
    )

    db.add(simulation)

    db.commit()

    db.close()

    # =====================================
    # METRICS
    # =====================================

    return {

        "total_compute_energy":

            float(
                results[
                    "optimized_compute"
                ].sum()
            ),

        "total_grid_import":

            float(
                results[
                    "optimized_grid_import"
                ].sum()
            ),

        "final_battery_soc":

            float(
                results[
                    "optimized_soc"
                ].iloc[-1]
            ),

        "average_price":

            float(
                results[
                    "price"
                ].mean()
            ),

        "timeseries":

            results.reset_index().to_dict(
                orient = "records"
            )

    }
