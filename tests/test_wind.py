from backend.simulator.weather import WeatherConfig, WeatherGenerator
from backend.simulator.wind import WindConfig, WindFarm

weather = WeatherGenerator(
    WeatherConfig(days=3)
).generate()

wind = WindFarm(
    WindConfig(capacity_mw=80)
)

wind_power = wind.generate(weather)

print(wind_power.head(30))
print(wind_power.describe())
