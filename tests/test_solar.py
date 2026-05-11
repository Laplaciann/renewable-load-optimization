from backend.simulator.weather import WeatherConfig, WeatherGenerator
from backend.simulator.solar import SolarConfig, SolarPlant

cfg = WeatherConfig(days=3)
weather = WeatherGenerator(cfg).generate()

solar = SolarPlant(SolarConfig(capacity_mw=100))
solar_power = solar.generate(weather)

print(solar_power.head(30))
print(solar_power.describe())
