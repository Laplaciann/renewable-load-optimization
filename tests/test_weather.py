from backend.simulator.weather import WeatherConfig, WeatherGenerator
import matplotlib.pyplot as plt


cfg = WeatherConfig(days=3)
wg = WeatherGenerator(cfg)

df = wg.generate()

print(df.head())
print(df.describe())

fig, axes = plt.subplots(
    3,
    1,
    figsize=(14, 10),
    sharex=True
)

axes[0].plot(df.index, df["irradiance"])
axes[0].set_title("Solar Irradiance")
axes[0].set_ylabel("W/m²")

axes[1].plot(df.index, df["temperature"])
axes[1].set_title("Temperature")
axes[1].set_ylabel("°C")

axes[2].plot(df.index, df["wind_speed"])
axes[2].set_title("Wind Speed")
axes[2].set_ylabel("m/s")

plt.tight_layout()
plt.show()
